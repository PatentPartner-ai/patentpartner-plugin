# The sample packet

> This file is the contract every bundled packet meets. One packet is bundled: `samples/jujutsu-rebase-conflict-terms/`; what it does and does not include is in [`samples/README.md`](../samples/README.md). Build each packet once; the same files can feed a web Sample Case and this skill. A packet lives in `samples/<packet_id>/` beside this skill's `SKILL.md`, and nothing is added to or changed in that folder after it is packed.

## Rules for the packet

- **Public source only.** Built from public material under an open license. Bundled: **software**, the Jujutsu version-control repository (Apache-2.0, pinned `v0.48.0` at `7c41378`), using the disclosure already written for the public blog teardown. Planned: **hardware**, the open-hardware SO-ARM101 gripper disclosure and its CC BY 4.0 photograph. An issued patent can be added later as a third kind. No client text, client names, docket numbers or unpublished material anywhere in the packet, its file names or its manifest. Keep each source's license and attribution notice in the packet.
- **Real, unedited output.** One Patent Partner run, pinned to a build, with every stage output saved as it came out. No hand edits to the content, no re-runs merged in, no mock-ups, and no "illustrative" claims or excerpts prepared by hand (the blog teardown's Jujutsu claims 1-3 and paragraphs [0001]-[0004] are of that kind and cannot be used). If a stage output is not good, it stays as it is; that is what the audit is for. The one exception is formatting that the listing's format rules do not allow, such as math markers or code blocks: change only the formatting, set `edited_after_run: true`, and list every change in `run.edits_after_run`.
- **The input may have been edited; say so.** A disclosure that a person corrected before the run is a fair input (that is how practitioners work), but the manifest must record it (`input_edited_by_person: true`) and the skill tells the user.
- **Issued-patent samples only:** the run's input is the patent's description and drawings; the issued claims are held back, stored as `06-ISSUED-CLAIMS.md`, and used only in step 5.
- **Stable ids.** Source paragraphs carry ids (`[S001]` style; an issued patent keeps its own `[0001]` numbers). Claim limitations get ids such as `1a`, `1b`, `3a`. Ids are added without moving any line, so line N of the upload is still line N of `00-SOURCE.md`; the outputs cite the upload by file name and line number, and the manifest says so (`source.line_numbers`).
- **Outcome-level only.** No internal stage prompts, model names, model settings or pipeline recipes in any file. The manifest names the Patent Partner version, not how it works inside.

## Files

| File | Required | Holds |
| --- | --- | --- |
| `MANIFEST.json` | Yes | See below |
| `00-SOURCE.md` | Yes | The run's input disclosure, as uploaded, with paragraph ids added and any formatting changes listed in the manifest |
| `00-FIGURES/` | Hardware: yes | The reference photo or drawings the run used, with their license |
| `01-UNDERSTOOD.md` | Yes | Patent Partner's account of what it understood, what is missing or unclear and its questions for the inventor, unedited apart from listed formatting changes. Later stages save it again with their notes; pack the last saved version and name it in the manifest (`run.understood_version`) |
| `02-CLAIMS.md` | Yes | Patent Partner's claim set, unedited apart from listed formatting changes |
| `03-SUPPORT-TRACE.json` | Only if the app exported one | For each claim: its limitations (`id`, `text`) and the source paragraph ids Patent Partner cites for each. Exported as the app produced it, never built by hand afterwards. Without it the audit still runs: the user's agent finds the support itself and says the citations were not checked |
| `04-SPECIFICATION.md` | Yes | Patent Partner's specification, unedited apart from listed formatting changes, with its own paragraph numbers |
| `05-FIGURES/` | No | Patent Partner's figures and their descriptions, if the run produced them |
| `06-ISSUED-CLAIMS.md` | Issued-patent samples only | The claims as issued, copied from the public USPTO record, with the source URL |
| `07-SOURCE-PINS.md` | Software: yes | For each disclosure paragraph that describes code: repository, commit, file and line range |
| `LICENSE-NOTICES.md` | Yes | The source's license and attribution text |

## `MANIFEST.json`

`files` lists every other file in the packet, including anything under `00-FIGURES/` and `05-FIGURES/`. The skill stops if a listed file is missing or its hash differs.

`run.standard_text` lists the specification paragraphs that are Patent Partner's standard text, the same in every draft. Build the list by code, matching each paragraph word for word against the build's standard text; never by reading. `also_used_by_run`, `understood_version`, `standard_text`, `input_file_name_as_uploaded` and `line_numbers` are optional: the skill reads them when present.

Values in angle brackets are filled in per packet.

```json
{
  "packet_id": "<PACKET_ID>",
  "source": {
    "kind": "public_repo | open_hardware | issued_patent",
    "name": "<SOURCE_NAME>",
    "license": "<SPDX_ID>",
    "pinned_version": "<TAG_AND_COMMIT_OR_PATENT_NUMBER>",
    "public_url": "<URL>",
    "input_edited_by_person": true,
    "input_file_name_as_uploaded": "<FILE_NAME>",
    "line_numbers": "<HOW THE OUTPUTS CITE THE SOURCE>"
  },
  "run": {
    "patent_partner_version": "<APP_VERSION_OR_BUILD_SHA>",
    "run_date": "<YYYY-MM-DD>",
    "stages": ["disclosure", "claims", "specification"],
    "edited_after_run": false,
    "edits_after_run": ["<ONLY IF edited_after_run IS true: EACH FORMATTING CHANGE, FILE BY FILE>"],
    "support_trace": "app_export | none",
    "not_used_by_run": ["<FOR EXAMPLE: drawings the run never saw>"],
    "also_used_by_run": ["<FOR EXAMPLE: the app's own quick prior-art check>"],
    "understood_version": { "packed": 3, "saved_by_run": [1, 2, 3] },
    "standard_text": { "04-SPECIFICATION.md": ["[0012]", "[0059]"] }
  },
  "files": {
    "00-SOURCE.md": "sha256:<HASH>",
    "01-UNDERSTOOD.md": "sha256:<HASH>",
    "02-CLAIMS.md": "sha256:<HASH>",
    "03-SUPPORT-TRACE.json": "sha256:<HASH>",
    "04-SPECIFICATION.md": "sha256:<HASH>",
    "07-SOURCE-PINS.md": "sha256:<HASH>",
    "LICENSE-NOTICES.md": "sha256:<HASH>"
  }
}
```

## `03-SUPPORT-TRACE.json` shape

```json
{
  "claims": [
    {
      "claim": 1,
      "depends_on": null,
      "limitations": [
        { "id": "1a", "text": "<LIMITATION TEXT>", "cited_source": ["[0012]", "[0013]"] }
      ]
    }
  ]
}
```

## Adding another sample later

A new sample needs: a public source under a license that allows the excerpts; a disclosure short enough to audit in minutes (roughly under 40 paragraphs); a claim 1 of moderate length (5 to 8 limitations); and nothing that would make the comparison a story of its own. The manifest must also say what the run did **not** use (for example, drawings it never saw) so the audit does not credit the run with inputs it lacked.
