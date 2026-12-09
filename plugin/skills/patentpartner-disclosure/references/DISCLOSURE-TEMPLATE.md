# Disclosure file template

Used by step 5 of `patentpartner-disclosure`. Each `DISCLOSURE-<n>-<short-name>.md` follows this template.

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

## Leaving things out

The user may want to keep a detail secret, such as a tuned constant or a data source. Keep the detail itself only in `EVIDENCE-MAP.md`. In the disclosure, mark the gap at the statement it affects and again in open points: say what kind of thing is withheld and which step depends on it, without revealing it. Do not replace it with an account of how it works, and do not invent a substitute. A reworded secret is still the secret: "four of every five" gives away 0.8. Tell the user plainly that leaving out technical detail can limit what a later application can support, and that the effect of a withheld detail is a question for their practitioner.
