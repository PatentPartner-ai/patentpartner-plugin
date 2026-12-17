"""Stand-in tests for tools/launch_private_claude.py.

These never run real Claude. A fake `claude` on PATH records each call, so the
tests check the launcher's own mechanics: when it stops, that it does not call
Claude before an exact `Y`, and the exact argv and working folder it hands over.
They do not test Claude Code's flag parsing, isolation or skill-following.

Run: python3 -m unittest discover -s tests -v   (Python 3, POSIX)
"""

import os
import pty
import select
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

LAUNCHER = Path(__file__).resolve().parents[1] / "tools" / "launch_private_claude.py"
SKILLS = LAUNCHER.parents[1] / "plugin" / "skills"
PROMPT = b"press Enter to stop"
TIMEOUT = 20  # seconds per launcher run

SCOPES = {
    "disclosure": ("patentpartner-disclosure",
                   "source files, local Git history, design records, and dates and ownership facts",
                   "~/patentpartner-disclosures/"),
    "filing": ("patentpartner-provisional-filing",
               "filing drafts and records, and bibliographic, inventor, applicant, and eligibility facts",
               "~/patentpartner-filings/"),
}


def skill_notice(skill_dir):
    """The notice line under "## Who sees what" in the bundled skill."""
    lines = (skill_dir / "SKILL.md").read_text(encoding="utf-8").splitlines()
    return next(l[2:] for l in lines[lines.index("## Who sees what"):] if l.startswith("> "))


def expected_approval_context(scope, skill_dir, output_folder):
    """The full instruction text the launcher must hand to Claude."""
    return (
        "The user has just seen the local intake notice and typed Y in the trusted launcher, "
        "confirming their authority and the approved Claude account and workspace for this folder. "
        f"That confirmation covers {scope} in this working folder, processed by the approved Claude "
        "service under the active account settings. Your first user-visible message, before any tool call "
        "(including reading the skill or the repository), must be this notice, word for word: "
        f"{skill_notice(skill_dir)} "
        "Do not say it was already shown; the user has not seen it in this chat. "
        f"You may read the bundled skill folder at {skill_dir}; it holds instructions, not matter material. "
        "Ask the user separately before reading any other material outside this working folder, and before "
        f"writing outside it, including to the skill's default output folder {output_folder}. "
        "The confirmation does not cover access to material the skill excludes, or any other transfer: "
        "do not send matter material to another service, connector, website or tool destination."
    )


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
        # PATH never includes a system folder, so a real claude can never be found.
        # The stand-ins below use only /bin/sh builtins.
        self.empty = self.tmp / "empty-path"
        self.empty.mkdir()
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        # Fake claude: records cwd and every argument, one per line, then exits 0.
        make_exe(self.bin / "claude", (
            "#!/bin/sh\n"
            f'{{ echo "CWD=$(pwd -P)"; for a in "$@"; do printf "ARG=%s\\n" "$a"; done; }} >> "{self.log}"\n'
        ))

    # --- helpers -----------------------------------------------------------
    def env(self, path=None):
        return {"PATH": path or str(self.bin), "HOME": str(self.tmp), "LANG": "C.UTF-8"}

    def run_tty(self, answer, *args, launcher=LAUNCHER, path=None):
        """Run the launcher on a pseudo-terminal and type `answer` at the prompt.

        answer may be a string (sent with Enter), "EOF" (Ctrl-D) or "INT" (Ctrl-C).
        Returns (exit code, output, whether the prompt was shown).
        """
        pid, fd = pty.fork()
        if pid == 0:
            os.execve(sys.executable, [sys.executable, "-I", str(launcher), *args], self.env(path))
        out, sent = b"", False
        deadline = time.monotonic() + TIMEOUT
        while True:
            remaining = deadline - time.monotonic()
            ready = select.select([fd], [], [], max(remaining, 0))[0] if remaining > 0 else []
            if not ready:
                os.kill(pid, signal.SIGKILL)
                os.waitpid(pid, 0)
                os.close(fd)
                self.fail(f"launcher did not finish within {TIMEOUT}s; output so far: {out[-500:]!r}")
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
                                      env=self.env(), capture_output=True, text=True, timeout=TIMEOUT)
                self.assertEqual(proc.returncode, 2)
                self.assertNotIn("Proposed workspace", proc.stdout)
        self.assert_not_called()

    def test_piped_stdin_stops(self):
        proc = subprocess.run([sys.executable, "-I", str(LAUNCHER), "disclosure", str(self.target)],
                              input="Y\n", env=self.env(), capture_output=True, text=True, timeout=TIMEOUT)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("interactive terminal", proc.stderr)
        self.assert_not_called()

    def test_stdout_not_a_terminal_stops(self):
        master, slave = pty.openpty()
        try:
            proc = subprocess.run([sys.executable, "-I", str(LAUNCHER), "disclosure", str(self.target)],
                                  stdin=slave, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  env=self.env(), timeout=TIMEOUT)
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
        code, out, _ = self.run_tty("Y", "disclosure", str(self.target), path=str(self.empty))
        self.assertEqual(code, 1)
        self.assertIn("Claude Code and the bundled skill must both be available", out)

    def test_unusable_claude_fails_closed(self):
        broken = self.tmp / "broken"
        broken.mkdir()
        make_exe(broken / "claude", "not a valid executable\n")
        code, out, _ = self.run_tty("Y", "disclosure", str(self.target), path=str(broken))
        self.assertEqual(code, 1)
        self.assertIn("without symlinks and an installed Claude CLI", out)

    def test_missing_skill_fails_closed(self):
        copy = self.tmp / "repo-copy" / "tools" / LAUNCHER.name
        copy.parent.mkdir(parents=True)
        shutil.copy(LAUNCHER, copy)
        code, out, _ = self.run_tty("Y", "disclosure", str(self.target), launcher=copy)
        self.assertEqual(code, 1)
        self.assertIn("bundled skill must both be available", out)
        self.assert_not_called()

    def test_missing_notice_fails_closed(self):
        copy = self.tmp / "repo-copy"
        (copy / "tools").mkdir(parents=True)
        shutil.copy(LAUNCHER, copy / "tools" / LAUNCHER.name)
        shutil.copytree(SKILLS, copy / "plugin" / "skills")
        skill = copy / "plugin" / "skills" / "patentpartner-disclosure" / "SKILL.md"
        skill.write_text(skill.read_text().replace("## Who sees what", "## Other"))
        code, out, _ = self.run_tty("Y", "disclosure", str(self.target), launcher=copy / "tools" / LAUNCHER.name)
        self.assertEqual(code, 1)
        self.assertIn("privacy notice could not be read", out)
        self.assert_not_called()

    def test_claude_exit_status_passes_through(self):
        failing = self.tmp / "failing"
        failing.mkdir()
        make_exe(failing / "claude", "#!/bin/sh\nexit 7\n")
        code, _, _ = self.run_tty("Y", "disclosure", str(self.target), path=str(failing))
        self.assertEqual(code, 7)

    # --- after consent, the handover ---------------------------------------------
    def test_exact_handover(self):
        skills = SKILLS
        for workflow, (skill, scope, output) in SCOPES.items():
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
                self.assertEqual(args[7], expected_approval_context(scope, skills / skill, output))
                self.assertEqual(args[8], "--")
                self.assertEqual(args[9], f"Follow the bundled {skill} skill at {skills / skill / 'SKILL.md'} "
                                          "and start the approved workflow.")
                self.assertEqual(len(args), 10)


if __name__ == "__main__":
    unittest.main()
