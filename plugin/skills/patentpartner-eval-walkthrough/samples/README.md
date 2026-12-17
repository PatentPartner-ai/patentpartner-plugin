# Samples

One sample is bundled. This note sits outside the sample's folder because the packet is frozen: nothing is added to it after it is packed, and `MANIFEST.json` lists the SHA-256 of every file. The one change since packing is formatting the Claude plugin directory would not accept (math markers, one code block and two words), listed file by file in the manifest under `run.edits_after_run`.

## `jujutsu-rebase-conflict-terms` (software)

A frozen Patent Partner run, unedited apart from those formatting changes, on a disclosure written from the public Jujutsu version-control repository ([jj-vcs/jj](https://github.com/jj-vcs/jj), Apache-2.0, release v0.48.0 at commit `7c41378`). The Jujutsu project is not affiliated with Patent Partner and has not endorsed this sample. Nothing was filed from it.

What the sample is:

- One real run on the live Patent Partner app on December 10, 2026, through four stages: disclosure, claims, figures and specification. Each output is packed as the app saved it.
- The input disclosure was prepared by a person from the public repository. The manifest records this (`input_edited_by_person: true`).

What the sample is not:

- The final Review stage was not run.
- Expert Evaluation was not run. It was not available to the demo account used.
- The drawing sheets are not bundled. The run delivered seven sheets (FIG. 1, FIGS. 2A to 2E and FIG. 3). FIGS. 4 and 5 are attorney-drawn placeholders: planned in the figure plan, not drawn. The figure plan is bundled (`05-FIGURES/FIGURE-PLAN.md`).
- No support trace was exported (`support_trace: "none"`). The walkthrough's support checks are made by your own agent on a sample of the claims. They are not exhaustive.
- The app's quick prior-art check ran before the claims stage. Its report is not in the packet.

Whatever the audit finds in this sample stays in it. The outputs are not corrected after the run.
