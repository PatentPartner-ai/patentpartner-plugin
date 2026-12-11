"""Stand-in tests for plugin/scripts/launch_private_claude.py.

These never run real Claude. A fake `claude` on PATH records each call, so the
tests check the launcher's own mechanics: when it stops, that it does not call
Claude before an exact `Y`, and the exact argv and working folder it hands over.
They do not test Claude Code's flag parsing, isolation or skill-following.

Run: python3 -m unittest discover -s tests -v   (Python 3, POSIX)
"""

import os
import pty
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LAUNCHER = Path(__file__).resolve().parents[1] / "plugin" / "scripts" / "launch_private_claude.py"
PROMPT = b"press Enter to stop"
SYSTEM_PATH = "/usr/bin:/bin"


def make_exe(path, body):
    path.write_text(body)
    path.chmod(path.stat().st_mode | stat.S_IXUSR)


class LauncherTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, self.tmp)
        self.target = self.tmp / "target"
        self.target.mkdir()
        self.log = self.tmp / "calls.log"
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        # Fake claude: records cwd and every argument, one per line, then exits 0.
        make_exe(self.bin / "claude", (
            "#!/bin/sh\n"
            f'{{ echo "CWD=$(pwd -P)"; for a in "$@"; do printf "ARG=%s\\n" "$a"; done; }} >> "{self.log}"\n'
        ))

    # --- helpers -----------------------------------------------------------
    def env(self, path=None):
        return {"PATH": path or f"{self.bin}:{SYSTEM_PATH}", "HOME": str(self.tmp), "LANG": "C.UTF-8"}

    def run_tty(self, answer, *args, launcher=LAUNCHER, path=None):
        """Run the launcher on a pseudo-terminal and type `answer` at the prompt.

        answer may be a string (sent with Enter), "EOF" (Ctrl-D) or "INT" (Ctrl-C).
        Returns (exit code, output, whether the prompt was shown).
        """
        pid, fd = pty.fork()
        if pid == 0:
            os.execve(sys.executable, [sys.executable, "-I", str(launcher), *args], self.env(path))
        out, sent = b"", False
        while True:
            try:
                chunk = os.read(fd, 4096)
            except OSError:
                break
            if not chunk:
                break
            out += chunk
            if not sent and PROMPT in out:
                key = {"EOF": b"\x04", "INT": b"\x03"}.get(answer, answer.encode() + b"\r")
                os.write(fd, key)
                sent = True
        _, status = os.waitpid(pid, 0)
        os.close(fd)
        return os.waitstatus_to_exitcode(status), out.decode(errors="replace"), sent

    def calls(self):
        return self.log.read_text().splitlines() if self.log.exists() else []

    def assert_not_called(self):
        self.assertEqual(self.calls(), [], "claude must not be called")

    # --- before consent ------------------------------------------------------
    def test_invalid_arguments_stop_without_calling_claude(self):
        for args in (["disclosure", "relative/path"],
                     ["disclosure", f"{self.target}/../target"],
                     ["disclosure", "/"],
                     ["other", str(self.target)]):
            with self.subTest(args=args):
                proc = subprocess.run([sys.executable, "-I", str(LAUNCHER), *args],
                                      env=self.env(), capture_output=True, text=True)
                self.assertEqual(proc.returncode, 2)
                self.assertNotIn("Proposed workspace", proc.stdout)
        self.assert_not_called()

    def test_piped_stdin_stops(self):
        proc = subprocess.run([sys.executable, "-I", str(LAUNCHER), "disclosure", str(self.target)],
                              input="Y\n", env=self.env(), capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("interactive terminal", proc.stderr)
        self.assert_not_called()

    def test_stdout_not_a_terminal_stops(self):
        master, slave = pty.openpty()
        try:
            proc = subprocess.run([sys.executable, "-I", str(LAUNCHER), "disclosure", str(self.target)],
                                  stdin=slave, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  env=self.env(), timeout=20)
        finally:
            os.close(slave)
            os.close(master)
        self.assertEqual(proc.returncode, 1)
        self.assertIn(b"interactive terminal", proc.stderr)
        self.assert_not_called()

    def test_every_answer_but_exact_capital_y_stops(self):
        for answer in ("n", "y", "", " Y", "Y ", "YES", "EOF", "INT"):
            with self.subTest(answer=answer):
                code, out, shown = self.run_tty(answer, "disclosure", str(self.target))
                self.assertTrue(shown)
                self.assertEqual(code, 1)
                self.assertIn("Stopped before opening the workspace or starting Claude.", out)
        self.assert_not_called()

    def test_notice_states_limits(self):
        _, out, _ = self.run_tty("n", "disclosure", str(self.target))
        self.assertIn("not a sandbox", out)
        self.assertIn("managed-plugin hooks", out)

    # --- after consent, failing closed ----------------------------------------
    def test_bad_targets_fail_closed(self):
        (self.tmp / "afile").write_text("x")
        (self.tmp / "link-last").symlink_to(self.target)
        (self.tmp / "link-mid").symlink_to(self.tmp)
        for target in (self.tmp / "link-last",
                       self.tmp / "link-mid" / "target",
                       self.tmp / "missing",
                       self.tmp / "afile"):
            with self.subTest(target=target.name):
                code, out, _ = self.run_tty("Y", "disclosure", str(target))
                self.assertEqual(code, 1)
                self.assertIn("without symlinks", out)
        self.assert_not_called()

    def test_no_claude_on_path_fails_closed(self):
        code, out, _ = self.run_tty("Y", "disclosure", str(self.target), path=SYSTEM_PATH)
        self.assertEqual(code, 1)
        self.assertIn("Claude Code and the bundled skill must both be available", out)

    def test_unusable_claude_fails_closed(self):
        broken = self.tmp / "broken"
        broken.mkdir()
        make_exe(broken / "claude", "not a valid executable\n")
        code, out, _ = self.run_tty("Y", "disclosure", str(self.target), path=f"{broken}:{SYSTEM_PATH}")
        self.assertEqual(code, 1)
        self.assertIn("without symlinks and an installed Claude CLI", out)

    def test_missing_skill_fails_closed(self):
        copy = self.tmp / "plugin-copy" / "scripts" / LAUNCHER.name
        copy.parent.mkdir(parents=True)
        shutil.copy(LAUNCHER, copy)
        code, out, _ = self.run_tty("Y", "disclosure", str(self.target), launcher=copy)
        self.assertEqual(code, 1)
        self.assertIn("bundled skill must both be available", out)
        self.assert_not_called()

    def test_claude_exit_status_passes_through(self):
        failing = self.tmp / "failing"
        failing.mkdir()
        make_exe(failing / "claude", "#!/bin/sh\nexit 7\n")
        code, _, _ = self.run_tty("Y", "disclosure", str(self.target), path=f"{failing}:{SYSTEM_PATH}")
        self.assertEqual(code, 7)

    # --- after consent, the handover ---------------------------------------------
    def test_exact_handover(self):
        skills = LAUNCHER.parents[1] / "skills"
        for workflow, skill, output in (
                ("disclosure", "patentpartner-disclosure", "~/patentpartner-disclosures/"),
                ("filing", "patentpartner-provisional-filing", "~/patentpartner-filings/")):
            with self.subTest(workflow=workflow):
                self.log.unlink(missing_ok=True)
                code, _, _ = self.run_tty("Y", workflow, str(self.target))
                self.assertEqual(code, 0)
                lines = self.calls()
                self.assertEqual(lines[0], f"CWD={self.target}")
                args = [line[4:] for line in lines[1:]]
                self.assertEqual(args[:6], ["--safe-mode", "--strict-mcp-config", "--mcp-config",
                                            '{"mcpServers":{}}', "--add-dir", str(skills / skill)])
                self.assertEqual(args[6], "--append-system-prompt")
                self.assertIn(output, args[7])
                self.assertIn(str(skills / skill), args[7])
                self.assertEqual(args[8], "--")
                self.assertEqual(args[9], f"Follow the bundled {skill} skill at {skills / skill / 'SKILL.md'} "
                                          "and start the approved workflow.")
                self.assertEqual(len(args), 10)


if __name__ == "__main__":
    unittest.main()
