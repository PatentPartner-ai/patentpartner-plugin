> [S001] **Illustrative drafting from Jujutsu’s public source.**
>
> [S002] Jujutsu — The Jujutsu Authors and contributors. Apache-2.0. Source snapshot: v0.48.0, commit 7c41378fabc3603d72c4b77fc3ab77cc0aab1412.
> [S003] [Repository](https://github.com/jj-vcs/jj) · [License](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/LICENSE) · [Release v0.48.0](https://github.com/jj-vcs/jj/releases/tag/v0.48.0) · [Commit](https://github.com/jj-vcs/jj/tree/7c41378fabc3603d72c4b77fc3ab77cc0aab1412)
>
> [S004] Patent Partner demonstrates how existing public code can be described in disclosure and patent-style language. This example makes no claim of Patent Partner inventorship or ownership of the mechanism, maintainer endorsement, novelty, or patentability.

[S005] **Demonstration brief.** Illustrate how Jujutsu carries an unresolved tree expression into a later rebase and cancels equal opposing tree references. Prepare one illustrative independent claim and a short specification excerpt, with each technical limitation linked to the source. Original contributor intent and inventorship remain outside the established record.

[S006] This is the demo author's brief for this exercise. It is not a statement by any Jujutsu contributor, and no contributor was interviewed.

[S007] **How this document was prepared.** The 13 sections were first drafted on 2026-12-09 with the public repository disclosure skill ([patentpartner-plugin v0.5.5](https://github.com/PatentPartner-ai/patentpartner-plugin/blob/da59c42f4645ca8da73f35541ce6f541790fb47b/plugin/skills/patentpartner-disclosure/SKILL.md)), run locally in Codex against the pinned public source. A review pass the same day (GTM-242) added this header, the brief, the inline source pointers and the narrowed wording by hand. No hosted Patent Partner drafting workflow ran.

[S008] **Markers.** *(fixed logic)* and *(in the code)* mark behavior supported by the cited pinned source. *(docs only)* marks a statement taken from the project's documentation and not checked in code here. *(measured)* marks a result observed in the recorded fixture. *(proposed)* marks this exercise's own explanation or generalization. *(unknown)* marks an open question.

[S009] **What is thin:** Two runs cover one single-file stack. Other rewrite patterns, the same-edit acceptance policy and performance remain unmeasured. The second run is supported by logged assertions; its raw output was not kept (see §9).

## 1. Title

[S010] Cancelling opposing tree terms during a repository rebase

## 2. Problem

[S011] A repository rebase changes the parent state against which a commit's change is applied. The commit can already contain a conflict from an earlier rewrite. The next rewrite needs enough information about the earlier inputs to recombine their changes with the new parent state and preserve any conflict that remains.

## 3. Earlier approaches

[S012] The project's design notes describe a workflow in which file conflicts are resolved before a merge is finished (docs only). They also distinguish the working-copy display of a conflict from the stored input terms (docs only). For the example here, the stored terms let a later recombination proceed while the first rebase remains unresolved. Earlier alternatives adopted or rejected by the contributors are unknown.

## 4. What it does

- [S013] **Broad.** A repository merge component retains a structured expression of an unresolved tree. A later tree operation combines that expression with new inputs, cancels equal tree references having opposite added and removed roles, and constructs a replacement tree state from the surviving terms.
- [S014] **Middle.** The expression is an ordered sequence that alternates added and removed tree references, starting with an added one ([`core/src/merge.rs` L179–L188](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L179-L188), `Merge`). The nested expressions of a merge are flattened into one ordered sequence ([`core/src/merge.rs` L717–L731](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L717-L731), `flatten`). An added reference and a removed reference that are equal are omitted as a pair. The removed reference need not sit next to the added one ([`core/src/merge.rs` L345–L391](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L345-L391), `get_simplified_mapping`). The surviving references, and any labels carried with them, form the replacement expression.
- [S015] **Exact.** Start with an index mapping over the flattened sequence. Take each added position in turn and compare its tree reference with the references at the removed positions. On the first equal reference, swap the added entry into the slot after the matched removed entry, delete that pair from the mapping and examine the entry now at the same position. With no match, advance to the next added position. The swap can change the relative order of the entries that remain, so retained terms are not guaranteed to keep their original sequence order. Read the original values through the finished mapping to build the simplified expression (same lines, `apply_simplified_mapping`). When conflict labels are present, each label is paired with its tree reference, the comparison uses the reference only, and the labels paired with surviving references are separated back out ([`core/src/conflict_labels.rs` L107–L120](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/conflict_labels.rs#L107-L120), `simplify_with`). Labels are not part of the equality test. The inspected code carries labels with surviving terms; it does not promise that every provenance label is kept across later rewrites.

## 5. How it works, step by step

1. [S016] **Choose the bases (fixed logic).** The history rewrite component receives a commit and its replacement parents. It obtains the tree for the old parent set, the tree for the new parent set and the pre-rewrite commit tree. These three inputs define the tree change to apply ([`lib/src/rewrite.rs` L257–L287](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/lib/src/rewrite.rs#L257-L287)).
2. [S017] **Flatten the combined expressions (fixed logic).** The tree merge component receives the three tree inputs from step 1. Any input may already contain multiple terms. It substitutes the nested terms into the outer merge, accounting for the role of each term, and produces one sequence of tree references. Associated conflict labels, where present, are flattened in corresponding order ([`core/src/merged_tree.rs` L375–L406](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merged_tree.rs#L375-L406), `merge_no_resolve`; [`core/src/merge.rs` L717–L731](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L717-L731)).
3. [S018] **Find the opposing equal pairs (fixed logic).** The simplifier receives the flattened sequence from step 2. It starts with a mapping of the sequence positions, compares each added identifier against the removed identifiers anywhere in the sequence and removes a matched pair from the mapping. For a pair that cancels, neither reference contributes to the remainder. If an add term has no match, it stays in the mapping and the scan advances ([`core/src/merge.rs` L345–L391](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L345-L391)).
4. [S019] **Construct the updated tree (fixed logic).** The tree merge component reads the surviving identifiers using the mapping from step 3. It keeps any associated labels aligned with the identifiers that survived. It constructs the replacement tree state. Remaining opposing terms can still express an unresolved conflict. A single retained term can represent a resolved tree ([`core/src/conflict_labels.rs` L107–L120](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/conflict_labels.rs#L107-L120); [`core/src/merged_tree.rs` L375–L406](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merged_tree.rs#L375-L406)).

[S020] **Relationship to the complete rebase.** After constructing the simplified merge representation, the enclosing merge operation invokes recursive conflict resolution. The reported commit statuses and file readbacks test the complete rebase pipeline. Those observations alone do not isolate the contribution of term cancellation from the subsequent resolution stage. The call order is in [`core/src/merged_tree.rs` L375–L406](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merged_tree.rs#L375-L406): `merge` calls `merge_no_resolve` and then `resolve`.

[S021] **Source-derived illustration; not an instrumented trace of the recorded run (proposed).** Let O denote the empty-root tree and A/B the original parent/child trees. If the intermediate representation is R = O − A + B, then rebasing that representation back onto A gives:
[S022]
```text
A − O + R
= A − O + O − A + B
→ B
```

[S023] These symbols denote tree references, not commit IDs or literal file contents. The illustration follows the cancellation rule in the cited source. It was not read out of the recorded run.

[S024] **Worked trace (measured).** The local fixture uses one file whose complete contents change from A to B to C across successive commits, with an empty working-copy commit after C. It follows the first rebase-out/back scenario of the upstream test ([`cli/tests/test_repo_change_report.rs` L18–L60](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/cli/tests/test_repo_change_report.rs#L18-L60); the whole test function continues through L106). The first rebase moves the stack rooted at B onto the empty root. Both B and C change from clean to conflicted. A status read between the commands leaves the conflicts in place. A second rebase uses A as the destination. B and C then report clean. The per-commit file readbacks report B and C respectively. This sequence describes a subsequent successful rebase. Interruption, failed-write recovery and retries were outside the recorded tests (unknown).

## 6. Models

[S025] The traced transformation uses fixed repository and tree-merge logic.

## 7. Essential and optional

[S026] The prior unresolved expression must remain available to the later merge. Flattening and identifier comparison must preserve each term's add or remove role, so an equal term cancels only an opposing one ([`core/src/merge.rs` L717–L731](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L717-L731), [L345–L391](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L345-L391)). Conflict labels are conditional. The implementation has a route for an unlabeled tree sequence and a paired route that carries the labels corresponding to retained identifiers; labels do not take part in the comparison ([`core/src/conflict_labels.rs` L107–L120](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/conflict_labels.rs#L107-L120)). The local replay did not compare the two label modes (unknown).

## 8. Other ways to do each step

- [S027] **With and without labels (in the code).** Use the same tree-term cancellation when labels are absent. When labels are present, pair them with identifiers before applying simplification so every surviving label stays associated with its identifier ([`core/src/conflict_labels.rs` L107–L120](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/conflict_labels.rs#L107-L120)).
- [S028] **Same-edit policy (docs only).** When independently introduced edits are identical, the project describes a choice between accepting or retaining the conflict. This is a separate resolution rule. The documented acceptance policy can discard information in some subsequent rewrites. The fixture does not exercise that case ([`docs/technical/conflicts.md` L65–L79](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/docs/technical/conflicts.md#L65-L79)).

## 9. Effect

[S029] **Measured.** One scenario, repeated twice. The macOS arm64 release archive was downloaded from the public v0.48.0 release. Its SHA-256 matched the digest in the release metadata (`b07c08bb399066b4997322f368a2b55c0cac904e20027a2cd8ba0dbbcca65ede`), and the extracted binary reported `jj 0.48.0-7c41378fabc3603d72c4b77fc3ab77cc0aab1412`. That check identifies the release asset. It is not proof of a reproducible build or of exact source-to-binary correspondence.

[S030] The binary ran the fixture in two fresh local scratch repositories. In each run the subject commits B and C showed zero conflicted before the rewrite, two after moving onto root and zero after moving back onto A. These counts concern B and C. The additional empty working-copy commit is not counted. In each run a separate readback of the file at B returned B and at C returned C, the contents originally written to those commits.

[S031] Run 1 has a complete transcript. Run 2 is supported by the capture script's logged assertions and exit status; its raw output was not kept. Both are described in the [run receipts](http://127.0.0.1:3478/assets/jujutsu-run-receipts.txt), beside the [run 1 transcript](http://127.0.0.1:3478/assets/jujutsu-rebase.txt).

[S032] The comparison point is the pre-rebase reference statuses and file contents of the same fixture. The workload is the single-file stack described above. No timing or resource measurement was made. The observation is evidence for this sequence on this fixture, including its change of base. It does not show that every rebase can be reversed or that arbitrary conflicts resolve automatically. The single fixture limits what was measured; it is not a limit on what the source implementation can handle.

## 10. Comparison candidate

[S033] **Comparison candidate, unverified, not searched.** A workflow that requires resolving the displayed conflict before continuing is a candidate for a future comparison (docs only). The recorded behavior here is that the intermediate unresolved commits can participate in a later rewrite, and in this fixture their conflict flags clear with no edit to the conflicted file between the two rebases. A comparison run was outside scope (unknown).

## 11. Where it shows

[S034] A developer can observe conflicted and clean commit statuses and compare file contents across the two rewrites. Those observations characterize the behavior but are insufficient by themselves to establish how another implementation represents unresolved trees. The linkage between the observed output and the representation comes from the pinned source.

## 12. Who contributed what

[S035] The implementation and the upstream tests inspected here are the work of the Jujutsu project, The Jujutsu Authors and contributors, published under Apache-2.0 (inspected source, cited inline above). The design notes cited in §3 and §8 are the project's documentation (documentation). This exercise reproduced the upstream scenario on a local fixture and wrote the explanatory text, the illustrative claim and the specification excerpt. The record does not establish who made each original technical decision or when they did so (unknown).

## 13. Open points

[S036] Known from the inspected source: cancellation compares tree references for equality and requires opposite added and removed roles. Two terms with different references do not cancel at this step.

[S037] Open:

- [S038] How does the complete rebase pipeline, including the resolution stage that follows cancellation, behave when opposing terms have different tree references but the same contents for a file? (unknown; not measured in this replay)
- [S039] When more than one cancellation pairing is possible, which labels did the contributors intend to keep? (unknown; contributor intent was not established)
- [S040] What failure and interruption guarantees apply during a multi-commit rewrite? (unknown for this replay)
- [S041] What are the earliest publication and individual contribution dates for this specific mechanism? (unknown; the v0.48.0 date in the dates record is the publication date of the inspected release only)

## Pinned sources

[S042] All links point at commit `7c41378fabc3603d72c4b77fc3ab77cc0aab1412`. Source files carry "Copyright The Jujutsu Authors" headers and are licensed under [Apache-2.0](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/LICENSE).

| Statement | File and lines | Type |
| --- | --- | --- |
| [S043] Rebase inputs | [`lib/src/rewrite.rs` L257–L287](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/lib/src/rewrite.rs#L257-L287) | Implementation |
| [S044] Ordered merge representation | [`core/src/merge.rs` L179–L188](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L179-L188) | Implementation |
| [S045] Flattening | [`core/src/merge.rs` L717–L731](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L717-L731) | Implementation |
| [S046] Cancellation and application of the mapping | [`core/src/merge.rs` L345–L391](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merge.rs#L345-L391) | Implementation |
| [S047] Tree construction and subsequent resolution | [`core/src/merged_tree.rs` L375–L406](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/merged_tree.rs#L375-L406) | Implementation |
| [S048] Conditional label handling | [`core/src/conflict_labels.rs` L107–L120](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/core/src/conflict_labels.rs#L107-L120) | Implementation |
| [S049] First upstream rebase-out/back scenario | [`cli/tests/test_repo_change_report.rs` L18–L60](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/cli/tests/test_repo_change_report.rs#L18-L60) | Upstream test |
| [S050] Same-change policy and its documented limitation | [`docs/technical/conflicts.md` L65–L79](https://github.com/jj-vcs/jj/blob/7c41378fabc3603d72c4b77fc3ab77cc0aab1412/docs/technical/conflicts.md#L65-L79) | Documentation |
