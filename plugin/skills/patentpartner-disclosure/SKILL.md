---
name: patentpartner-disclosure
description: Turn a code repository into an invention disclosure that Patent Partner can draft a patent application from. Reads the repo through the user's own coding agent, finds the mechanisms that are specific to this codebase and that a competitor would have to copy, describes each at three levels of breadth, records the dates and ownership facts a patent practitioner will ask about, and writes a disclosure file for the user to review. Use when the user says "patent my code", "what could we patent in this repo", "prep a disclosure", "write an invention disclosure", "get this ready for a provisional", or asks whether their software has anything worth protecting. Patent Partner receives nothing until the user uploads the file themselves.
---

# Prepare an invention disclosure from a repository

A disclosure is the write-up a patent drafter works from: the problem, what the code does about it, and how. Most software teams never write one, so the drafter gets a pitch deck and guesses. This skill writes it from the code.

Think of it as the paper the repository never had. A research paper is a disclosure its authors wrote about their own code: related work is the earlier approaches, the method section is the mechanism, ablations show which parts matter, and experiments show the effect. Write those sections for this repo.

## What this is and is not

- It finds and describes. It does not decide whether anything can be patented, who owns it, or what a date means legally. Never write "patentable", "novel", "infringe" or "you own this". A registered patent attorney or agent evaluates patentability and filing questions; ownership and enforcement questions are for an attorney.
- It always produces a disclosure. Any system someone spent months building has a specific way of doing something. The job is to find it and describe it well. If the best candidate is thin, write it anyway and say what is thin at the top of the file.
- It does no prior-art search and must not promise the user that one will happen. A search query that describes an unfiled invention tells a third party what it is, so do not look anything up on the web for this task.
- It does not file anything and it is not legal advice.
- **No secret values in any output.** Never copy a value from `.env` files, credential files, private keys, secret stores or tokens into any file this skill writes, including `EVIDENCE-MAP.md` and other internal notes, or into the chat. If a secret file was opened by mistake, name only the kind of value (for example "a signing key") and mark it withheld.

## Who sees what

Say this to the user once, in two or three sentences, before reading the repo. It is a notice, not a question: continue unless they say stop.

- **The coding agent.** The agent running this skill sends what it reads to its model provider, as it does when it writes code. This skill adds no other destination. What is new is the write-up: the provider also processes the assembled description and anything the user tells the agent (dates, sales, who did what), under the same account settings. Run this in the agent, account and workspace that already work on this code. Do not copy the repository into a different AI tool to run it.
- **Those settings are the user's.** Whether the provider keeps the data or trains on it depends on the user's plan and settings. This skill does not make anything more private than those settings already do. For company code, the company's rules on AI tools apply. That choice and its consequences belong to the user.
- **Patent Partner.** Receives nothing from this skill. It receives a disclosure only when the user uploads the file, under the Patent Partner terms and privacy policy accepted at sign-in.

## Where things go

Write to a folder outside every repository: `~/patentpartner-disclosures/<repo>-<YYYY-MM-DD>/` unless the user names another place. Create it readable by the user only. Do not knowingly use a folder that syncs or is shared (iCloud Drive, Dropbox, OneDrive, Google Drive, a synced Desktop or Documents folder, a network share). Being outside git is not a privacy measure. If you cannot tell whether the location syncs or is backed up, say "storage not checked" in the handover and do not claim the files stay on the machine.

| File | Sent anywhere by this skill? | Holds |
| --- | --- | --- |
| `DISCLOSURE-<n>-<short-name>.md` | No. The user uploads it if they choose | One invention, in functional words |
| `DATES.md` | No | Events and ownership facts a practitioner will ask about |
| `CANDIDATES.md` | No | Every mechanism found, one line each |
| `EVIDENCE-MAP.md` | No | Where each statement comes from (`path:lines@commit`), the code-name table, and the details of anything left out on purpose |

Read only. Do not edit, commit or push in the repository.

## 1. Pin what you are reading

Record in `EVIDENCE-MAP.md`:

- Repository, branch, commit hash and date. If several repos form one system, name the set and pin each.
- Whether the working copy has uncommitted or untracked files. If a mechanism lives in them, say so and record a content hash; never cite that text as the commit.
- What the behaviour depends on that the repo does not contain: production settings, outside services, model weights, prompts. Give versions where known; otherwise list them as unknown.
- What is excluded and not read: vendored and generated code, dependencies, any path holding another company's or a client's material, and anything likely to hold secrets (credential files, private keys, secret stores, production data dumps, environment files). Use schemas, defaults and example configs instead. If a needed value is only in an excluded file, mark it unknown and continue.

## 2. Record the dates and the ownership facts

Write `DATES.md` before looking for inventions, because timing and ownership can matter more than any candidate.

**Events.** One row per event: what kind (public, public use, offer to sell, sale, shared in confidence), the date or the range it falls in, who saw it and on what terms, which version or feature was involved, and where you saw the evidence. Look for:

- the repository or any part of it being public, now or earlier (hosting visibility, forks, mirrors)
- a package, container or app-store release, under any name the project has used
- a launch, blog post, docs page, talk, demo or video
- customers or testers using it, with or without a confidentiality agreement
- any offer to sell, paid pilot or sale. Record the offer, the start of use and the invoice as separate dates

A tag or commit date is not a publication date. Record what the evidence shows and no more.

**Ownership facts.** No conclusions. For each person who designed the parts in question: employee, contractor or founder at the time; whether a written invention assignment to the company exists; whether any of it was built while employed elsewhere or with another company's equipment or information. Also the repository's own license and whether the code was ever released under it, and the license of any open-source code inside a mechanism.

Look in the repo first: release tags, changelogs, publish workflows, package metadata, license files. Then ask the user once, as one short checklist covering the event kinds and the ownership facts, and invite them to point at records. Do not turn each missing field into its own question. If they do not answer, mark those rows unknown and continue. "None found" is not "none happened".

After step 3, come back and note which candidate each event involved. A release that predates a mechanism did not disclose it.

Put this note at the top of the file, unchanged:

> Making an invention public, using it publicly, selling it or offering it for sale can limit or end patent rights. In the United States there is a one-year exception for some of the inventor's own disclosures. It is not a general year to wait, and it generally does not protect against what others publish independently. Sales under a confidentiality agreement can count. Other countries' rules differ and are often stricter. This file records dates and facts only. It does not set a deadline or say whether rights remain; a patent attorney or agent decides that.

## 3. Find the mechanisms

Look in three places.

**History and design records.** Commits and pull requests that name a problem and a fix, design docs, decision records, benchmarks, and approaches that were tried and reverted. Reverted approaches matter: they are the alternatives. Read the log, not every diff.

**Core source.** Logic that other modules depend on: planners, schedulers, engines, caches, compilers, protocol handlers. In a large repo, read the twenty most central files first. Do not treat tests as candidates, but read them as evidence of behaviour.

**Controlling relationships.** Schemas, config values and contracts between services that change behaviour, and the order of operations across small files. A mechanism split across a schema, two short handlers and an ordering rule never looks impressive in any one file. Trace it across them.

Strong signals: a comment or pull request that names a limitation and a workaround; a custom structure where a standard one would normally do; a benchmark or regression test; a decision record comparing options; a step that only makes sense because of an earlier step. Weak signals: plain create-read-update-delete code, page layout, glue between SDKs, business rules with no technical effect.

Docs, READMEs and comments point to candidates. They do not show that the code does it. Trace each essential step in the code at the pinned commit, and treat anything intended, disabled or not built as exactly that.

Write every mechanism found to `CANDIDATES.md`, one line each. Drop nothing. Then order them with two questions.

### First: is it specific to this codebase?

Would a competent engineer building this product from scratch end up doing it this way without seeing this code, because a standard, a file format, a framework default or a textbook technique requires it? If yes, it is ordinary engineering. Keep it in `CANDIDATES.md` and rank it below everything that is specific. What makes a mechanism specific is a recorded difference from the earlier approach (in this repo's history or in how the problem is usually handled) together with the effect of that difference.

### Then: the clone test

For the mechanisms that are specific, ask: *if someone rebuilt this product from the outside, with no access to the code, would they have to do this, or something equivalent, to give users the same result?* Count cost and speed as part of the result: if leaving it out makes the product noticeably slower or more expensive, a rebuild needs it.

- **Needed, and it shows.** Something observable outside (output, API behaviour, a file format) points to this mechanism and not just to its effect. Rank first.
- **Needed, but hidden.** A rebuild needs it, and nothing outside distinguishes it from other ways of getting the same effect. Rank second, and note that telling whether another product uses it would be hard.
- **Avoidable.** Another approach gives the same result at similar cost. Rank last among the specific ones.

Say what an outside observer could actually see and what that does and does not tell them. Fast responses show an effect; they do not show how it was achieved. If you cannot tell, write "visibility unknown".

Write one full disclosure, for the first-ranked mechanism. Add a second or third only for a distinct mechanism with its own relationship and its own effect. Three is the most. Everything else stays in `CANDIDATES.md` with its ranking reason.

## 4. Describe the invention

This is the part that takes judgment. The same mechanism can be described so narrowly that the description is useless to a drafter, or so loosely that it describes what everyone already does.

**Keep the relationship, at every level.** The invention is usually in how steps depend on each other: the order, a shared piece of state, a condition. A description that drops the relationship drops the invention.

| | Example |
| --- | --- |
| Code level: too narrow, and it leaks names | `CostLimiter.settle()` updates `rl:{tenant}` after `handler.run()` |
| Too loose: true of every product | "Limits how much each customer can use" |
| Right | "Reserves an estimated cost against a customer's budget before a request runs, then replaces the estimate with the cost measured while it ran" |

**Replace names, keep properties.** Say what a step does, not what it is called here: "stores in durable storage", not "writes to Postgres". But if the mechanism relies on an operation being atomic, ordered, unique, isolated or consistent, say so in words, because that property is often the point. Keep the table of code names and the functional name you chose in `EVIDENCE-MAP.md`. Use one name per thing throughout.

**Write three levels.**

1. **Broad.** The fewest operations, together with the order, shared state or condition that links them, that still produce the effect. The linking relationship belongs here, not in a later level.
2. **Middle.** Adds a constraint or design choice the code supports.
3. **Exact.** How this repo does it: the data kept, the sequence, the values used.

Each narrower level must still be true of everything the broader one says, for the same parts, data and conditions. Repeating the words is not enough. If the exact version has an exception the broad statement does not allow, fix the broad statement or describe a second version.

Continuing the example:

1. Reserve an estimated cost before the request runs, and after it runs replace the estimate with the measured cost.
2. The estimate comes from the measured costs of earlier requests of the same kind, and a reservation that is never corrected is released after a time limit.
3. The estimate is the median of the last 50 measured costs for the same route (the setting accepts 20 to 200; only 50 has been run); uncorrected reservations are released after 30 seconds; a correction never raises the budget above its cap.

The example is deliberately ordinary. The levels are the point.

**Values.** Report a value as what it is: the value used, a set of allowed values, the bounds a validator accepts, or values that were tested and what happened. Do not turn examples or endpoints into a range, and do not describe accepted bounds as a range that is known to work. If a value is read at run time and you cannot see it, give the expression and its units and mark the value unknown.

**A comparison candidate.** From the repo's own comparisons, its comments and general knowledge, name one well-known technique this could be compared with, and state the difference the repo's records support. Label it "comparison candidate, unverified, not searched". Do not assert that other techniques lack a feature; "closest comparison unknown" is an acceptable answer. Example: "Comparison candidate, unverified, not searched: token-bucket rate limiting, where the amount charged is set before the request runs. Recorded difference here: the charge is corrected afterwards with the measured cost."

**Essential and optional.** Feature flags, config options and fallback paths show what the mechanism can run without. Call a part optional only for a named setup in which the same effect was still produced without it. A part that can be switched off in a single-machine demo may be essential when several workers run.

## 5. Write the disclosure

Plain prose, functional names, no source code, no secrets, no customer names. Start the file with one line, **What is thin**, naming the weakest points (for example "effect not measured", "one essential detail withheld", "only one way of doing step 3 is known"). Then these sections, in order:

1. **Title.** What it does, in under twelve words.
2. **Problem.** The technical problem, and what happens without this.
3. **Earlier approaches.** How the problem was handled before, here or generally, and where that falls short. Include approaches the team tried and dropped.
4. **What it does.** The three levels.
5. **How it works, step by step.** Numbered steps. For each: which part of the system performs it, what comes in, what is done, what state it reads or changes, what goes out, and which earlier step it depends on. Mark each step as fixed logic, done by a model, or done by an outside service. Then one worked trace through the steps, including what happens on a retry or failure; if the values in it are made up, say "illustrative". A drafter turns the steps into a flowchart and the parts into a block diagram.
6. **Models.** Only if a machine-learning model is involved. If the effect comes from how the model is prepared, trained, calibrated or adjusted over time, describe those operations as steps, including the data representation and the update rule. If the model is a replaceable component, say what goes in, what comes out and what checks the output. If only an interface is visible, say the internals are unavailable; do not guess them.
7. **Essential and optional.** Include which version the team prefers and why, if they have a preference.
8. **Other ways to do each step.** Give alternatives where real ones exist, taken first from config options and reverted approaches. Label each one: in the code, described by a person, tried and dropped, or proposed by you. For each, state the relationship and conditions it has to preserve. Do not list a substitute that only shares the purpose. If no alternative keeps the guarantee, say so.
9. **Effect.** "Measured" needs a recorded result from a run of the version described, with the baseline, the workload and the conditions. Test code, an assertion or a target is not a measurement. Otherwise write "expected" and give the reason.
10. **Comparison candidate.** From step 4, with its label.
11. **Where it shows.** The clone-test answer: what someone outside could observe, and what that does and does not distinguish.
12. **Who contributed what.** For each essential step and for the combination as a whole: the technical instruction or decision each person gave, when, and where that is recorded. Record separately what an AI tool proposed, what a person then selected or changed, and who only implemented. Do not infer who conceived anything from account ownership, commit authorship, a general goal such as "make it faster", or acceptance of generated code. Leave gaps and conflicts visible.
13. **Open points.** Everything assumed, estimated, unknown or withheld, one line each.

**Mark the status of what you write.** A statement with no tag means you traced it in the code at the pinned commit. Tag anything else where it appears: (docs only), (told by the user), (proposed), (unknown). The tags go in the uploaded file, because the drafting step fills gaps it cannot see.

Length follows the invention; three to six pages is typical. Write enough that a person who works in the field could build it from the text. Claims have to be supported by the application as filed, and this document is where that support starts.

### Leaving things out

The user may want to keep a detail secret, such as a tuned constant or a data source. Keep the detail itself only in `EVIDENCE-MAP.md`. In the disclosure, mark the gap at the statement it affects and again in open points: say what kind of thing is withheld and which step depends on it, without revealing it. Do not replace it with an account of how it works, and do not invent a substitute. A reworded secret is still the secret: "four of every five" gives away 0.8. Tell the user plainly that leaving out technical detail can limit what a later application can support, and that the effect of a withheld detail is a question for their practitioner.

## 6. Check before handing over

- Every step names who performs it, its input, its action and its output, and no step uses a thing that was never introduced.
- The broad level states the linking relationship, and each narrower level is still true of the one above it.
- Every name in the code-name table is absent from each `DISCLOSURE` file, including case and spacing variants. So are file paths, internal hostnames, keys, tokens, email addresses and customer names. No secret value appears in any file this skill wrote, `EVIDENCE-MAP.md` included. Then read the prose once for wording that identifies a customer or gives away a withheld detail.
- Every effect is marked measured or expected, and every statement not traced in the code carries a tag.
- Every withheld detail appears as a gap in the disclosure and in open points.
- The words "patentable", "novel", "infringe" and "own" as a conclusion do not appear.
- `DATES.md` exists, its note is at the top, and each event names the candidate it involved or says unknown.

## 7. Hand over

Tell the user, in this order: the known public, use, offer and sale events and any important unknown dates or ownership facts, whatever their age, without computing a deadline or calling anything safe; the path of each disclosure, one sentence on what it covers and its "what is thin" line; where the files are and whether the storage was checked; and at most three open points whose answers would most strengthen the write-up. Finish the files before asking; do not wait for answers.

To draft from a disclosure, the user uploads the file to a project in Patent Partner themselves. This skill does not upload, and it starts no drafting in Patent Partner. If a Word file is wanted and `pandoc` is installed: `pandoc DISCLOSURE-1-<name>.md -o DISCLOSURE-1-<name>.docx`.
