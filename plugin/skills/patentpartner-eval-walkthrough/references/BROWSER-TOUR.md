# A shorter audit in a plain chat tab

For a user with no agent that can open files: they give one piece at a time to whatever AI chat they already use, or read it themselves. The sample's files are public in this skill's [`samples/` folder](https://github.com/PatentPartner-ai/patentpartner-plugin/tree/main/plugin/skills/patentpartner-eval-walkthrough/samples): open a file there and copy its text into the chat where a prompt says so. This is a shorter audit than the agent version: it checks claim 1 and the gap list. It skips the dependent claims, the specification passages, the claim tree, the scorecard and the file hashes. Same offer at the end. What the bundled sample does and does not include is in the [samples README](../samples/README.md).

Before the first prompt, tell the user: everything in the sample is public (built from open-licensed public material, named in the sample's `LICENSE-NOTICES.md`), and whatever they share goes to the chat tool they use, under their own account settings. Patent Partner receives nothing.

## Prompt 1: fact-stretching

Give the chat: the source description, then claim 1.

> Below are a patent description (paragraph numbers in brackets) and a draft claim written from it by drafting software.
> For each limitation of the claim, quote the shortest passage of the description that supports it, with its paragraph number.
> Mark each limitation Supported, Supported with broader wording, Partly supported (say which part), or Not found.
> Do not judge patentability. List any Not found or Partly supported limitation first.
>
> DESCRIPTION:
> (add it here)
>
> CLAIM:
> (add it here)

## Prompt 2: the gap list

Give the chat: the source description, the sections of `01-UNDERSTOOD.md` that list what is missing or unclear and the questions for the inventor (the headings vary by sample; in the bundled sample they are sections 14 and 15), then the draft specification.

If the sample's `MANIFEST.json` lists paragraphs under `run.standard_text`, add one line to the end of the prompt: "Paragraphs (list them) are the software's standard text, the same in every draft. Do not check them against the description."

> The drafting software flagged the gaps below as unclear in the description.
> For each gap: (1) confirm the description really is silent or ambiguous, or quote the passage that answers it;
> (2) check whether the draft specification fills the gap anyway, and quote it if so.
> Then name at most two gaps the list missed.
>
> DESCRIPTION:
> (add it here)
>
> FLAGGED GAPS:
> (add it here)
>
> DRAFT SPECIFICATION:
> (add it here)

## Prompt 3 (optional, issued-patent samples only): beside the issued claim

Give the chat: the draft claim 1 and the issued claim 1.

> Set these two claims side by side, split into aligned limitations, and say in words what each has that the other does not.
> The issued claim went through examination against prior art the drafting software never saw.
> Do not say which is broader, stronger or better.
>
> DRAFT CLAIM 1:
> (add it here)
>
> ISSUED CLAIM 1:
> (add it here)

## End

Same offer as step 7 of the skill, same wording, with the same email address.
