# DATES.md: events and ownership facts

Used by step 2 of `patentpartner-disclosure`. Write `DATES.md` with what this file asks for, before looking for inventions.

**Events.** One row per event: what kind (public, public use, offer to sell, sale, shared in confidence), the date or the range it falls in, who saw it and on what terms, which version or feature was involved, and where you saw the evidence. Look for:

- the repository or any part of it being public, now or earlier (hosting visibility, forks, mirrors)
- a package, container or app-store release, under any name the project has used
- a launch, blog post, docs page, talk, demo or video
- customers or testers using it, with or without a confidentiality agreement
- any offer to sell, paid pilot or sale. Record the offer, the start of use and the invoice as separate dates

A tag or commit date is not a publication date. Record what the evidence shows and no more. Call a release or version public only when evidence shows it was published (for example a registry page, a public release file or a dated public listing); otherwise record its kind as "publication unconfirmed".

**Ownership facts.** No conclusions. For each person who designed the parts in question: employee, contractor or founder at the time; whether a written invention assignment to the company exists; whether any of it was built while employed elsewhere or with another company's equipment or information. Also the repository's own license and whether the code was ever released under it, and the license of any open-source code inside a mechanism.

Look in the repo and prompt first: release tags, changelogs, publish workflows, package metadata, license files. Mark unanswered rows unknown and continue through the disclosure without pausing first, then include one short checklist covering the event kinds and the ownership facts in the handover so the user can fill gaps in one reply and point at records. Do not turn each missing field into its own question. "None found" is not "none happened".

After step 3, come back and note which candidate each event involved. A release that predates a mechanism did not disclose it.

Put this note at the top of the file, unchanged:

> Making an invention public, using it publicly, selling it or offering it for sale can limit or end patent rights. In the United States there is a one-year exception for some of the inventor's own disclosures. It is not a general year to wait, and it generally does not protect against what others publish independently. Sales under a confidentiality agreement can count. Other countries' rules differ and are often stricter. This file records dates and facts only. It does not set a deadline or say whether rights remain; a patent attorney or agent decides that.
