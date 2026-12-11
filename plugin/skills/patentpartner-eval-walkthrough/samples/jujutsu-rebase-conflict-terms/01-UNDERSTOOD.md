# Summary: CANCELLING OPPOSING REFERENCES IN UNRESOLVED TREE EXPRESSIONS

## 1. Files

- `DISCLOSURE-1-rebase-conflict-terms.md`: a written disclosure, prepared by a demonstration author from the public source code of an open-source version-control project, with inline pointers to pinned source lines, upstream tests and project documentation, and a record of a local replay of one upstream test scenario. It is not written by a contributor to that project: "no contributor was interviewed" (DISCLOSURE-1-rebase-conflict-terms.md, line 10). Read in full, 116 lines. Text only; it holds no pictures. The pages it links to (the pinned source files, the release page, the run receipts and the run 1 transcript at a local address) are not among the materials and were not opened; this agent has no web access.

Who speaks: there is no inventor statement anywhere in the materials. The file's statements are the demo author's account of the pinned source, each tagged by the author's own markers: (fixed logic) and (in the code) for behavior in the cited source, (docs only) for project documentation not checked in code, (measured) for the recorded replay, (proposed) for the author's own explanation, and (unknown) for open points (DISCLOSURE-1-rebase-conflict-terms.md, line 14). This summary treats the (fixed logic) and (in the code) statements as the facts of how the mechanism works, keeps (docs only) and (proposed) statements marked as such, and treats the demonstration brief as the requester's instructions, not as an inventor's request.

## 2. The invention in three sentences

- Problem: a rebase changes the parent state a commit's change is applied against, and "The commit can already contain a conflict from an earlier rewrite." The next rewrite needs enough information about the earlier inputs to recombine their changes with the new parent state and keep any conflict that remains (DISCLOSURE-1-rebase-conflict-terms.md, line 24).
- Fix: the merge component keeps an unresolved tree as a stored expression of added and removed tree references; a later rebase combines that expression with its new inputs, "cancels equal tree references having opposite added and removed roles, and constructs a replacement tree state from the surviving terms" (DISCLOSURE-1-rebase-conflict-terms.md, line 32).
- Benefit: "the stored terms let a later recombination proceed while the first rebase remains unresolved" (DISCLOSURE-1-rebase-conflict-terms.md, line 28); in the recorded fixture the intermediate conflicted commits took part in a later rebase and their conflict flags cleared with no edit to the conflicted file between the two rebases (DISCLOSURE-1-rebase-conflict-terms.md, line 82).

## 3. The inventive point

On a later rebase of a commit whose tree is still an unresolved tree expression, flatten that expression together with the rebase's new inputs into one sequence of added and removed tree references and cancel each added reference against an equal removed reference anywhere in the sequence, so that the replacement tree is built only from the surviving references. The demonstration brief frames it as how the implementation "carries an unresolved tree expression into a later rebase and cancels equal opposing tree references" (DISCLOSURE-1-rebase-conflict-terms.md, line 8); the broad form is at (DISCLOSURE-1-rebase-conflict-terms.md, line 32). This is the demo author's framing of public code, not an inventor's statement of contribution.

## 4. Software or hardware

Software. Every step is carried out by version-control program logic on stored tree references and commits (DISCLOSURE-1-rebase-conflict-terms.md, lines 38–41); no instrument, device or machine control is described. No intake gives a user answer to compare.

## 5. How it works

What starts it:
- A rebase of a commit onto replacement parents, where "The commit can already contain a conflict from an earlier rewrite." (DISCLOSURE-1-rebase-conflict-terms.md, line 24)
- The history rewrite component receives the commit and its replacement parents and obtains the tree for the old parent set, the tree for the new parent set and the pre-rewrite commit tree; "These three inputs define the tree change to apply" (fixed logic) (DISCLOSURE-1-rebase-conflict-terms.md, line 38).

The stored form:
- A tree expression is an ordered sequence that "alternates added and removed tree references, starting with an added one" (fixed logic) (DISCLOSURE-1-rebase-conflict-terms.md, line 33).
- Any of the three inputs may already be a tree expression with multiple terms, that is, an unresolved tree left by an earlier rewrite (DISCLOSURE-1-rebase-conflict-terms.md, line 39). The document calls keeping it a requirement: "The prior unresolved expression must remain available to the later merge." (DISCLOSURE-1-rebase-conflict-terms.md, line 63)

The steps, in order:
- Flatten. The tree merge component substitutes the nested terms of the three inputs into the outer merge, "accounting for the role of each term", and produces one sequence of tree references; conflict labels, where present, are flattened in corresponding order (fixed logic) (DISCLOSURE-1-rebase-conflict-terms.md, line 39). Flattening and comparison "must preserve each term's add or remove role, so an equal term cancels only an opposing one" (DISCLOSURE-1-rebase-conflict-terms.md, line 63).
- Find the opposing equal pairs. The simplifier starts with a mapping of the sequence positions, "compares each added identifier against the removed identifiers anywhere in the sequence" and removes a matched pair from the mapping; neither reference of a cancelled pair contributes to the remainder; an added reference with no match stays and the scan advances (fixed logic) (DISCLOSURE-1-rebase-conflict-terms.md, line 40). "The removed reference need not sit next to the added one" (DISCLOSURE-1-rebase-conflict-terms.md, line 33).
- The exact scan: take each added position in turn and compare its reference with the references at the removed positions; on the first equal reference, swap the added entry into the slot after the matched removed entry, delete that pair from the mapping and examine the entry now at the same position; with no match, advance to the next added position (DISCLOSURE-1-rebase-conflict-terms.md, line 34). Because of the swap, "retained terms are not guaranteed to keep their original sequence order" (DISCLOSURE-1-rebase-conflict-terms.md, line 34).
- Equality is of tree references only: "Two terms with different references do not cancel at this step." (DISCLOSURE-1-rebase-conflict-terms.md, line 94)
- Construct the replacement tree state. The tree merge component reads the surviving references through the finished mapping, keeps any labels aligned with the references that survived, and constructs the replacement tree state (DISCLOSURE-1-rebase-conflict-terms.md, line 41). "Remaining opposing terms can still express an unresolved conflict. A single retained term can represent a resolved tree." (DISCLOSURE-1-rebase-conflict-terms.md, line 41)

Beyond the core:
- After the simplified expression is built, the enclosing merge operation invokes recursive conflict resolution: the merge step calls the no-resolve merge first and the resolution step second (DISCLOSURE-1-rebase-conflict-terms.md, line 43). "Those observations alone do not isolate the contribution of term cancellation from the subsequent resolution stage." (DISCLOSURE-1-rebase-conflict-terms.md, line 43)
- Conflict labels: when present, each label is paired with its tree reference, the comparison uses the reference only, and the labels paired with surviving references are separated back out; "Labels are not part of the equality test." (DISCLOSURE-1-rebase-conflict-terms.md, line 34) The code carries labels with surviving terms but "does not promise that every provenance label is kept across later rewrites" (DISCLOSURE-1-rebase-conflict-terms.md, line 34).

What was observed (measured):
- Fixture: one file whose complete contents change from A to B to C across successive commits, with an empty working-copy commit after C, following the first rebase-out/back scenario of an upstream test (DISCLOSURE-1-rebase-conflict-terms.md, line 55).
- The first rebase moves the stack rooted at B onto the empty root and B and C turn from clean to conflicted; a status read between the commands leaves the conflicts in place; a second rebase onto A, and "B and C then report clean." File readbacks report B and C respectively (DISCLOSURE-1-rebase-conflict-terms.md, line 55).
- Illustration (proposed, not read out of the run): with O the empty-root tree and R = O − A + B, rebasing R back onto A gives A − O + O − A + B, which reduces to B (DISCLOSURE-1-rebase-conflict-terms.md, lines 45–53).

## 6. Variations

- Three levels of generality given by the document: broad (a later tree operation combines the retained expression with new inputs, cancels equal opposite-role references, builds a replacement from survivors) (DISCLOSURE-1-rebase-conflict-terms.md, line 32); middle (alternating ordered sequence, flattening, non-adjacent pair cancellation, labels carried with survivors) (DISCLOSURE-1-rebase-conflict-terms.md, line 33); exact (the index-mapping swap scan) (DISCLOSURE-1-rebase-conflict-terms.md, line 34).
- The broad form speaks of "A later tree operation" (DISCLOSURE-1-rebase-conflict-terms.md, line 32); every step pointer, the title and the measured trace are a rebase (DISCLOSURE-1-rebase-conflict-terms.md, lines 20, 38, 55).
- Without labels and with labels (in the code): the same cancellation runs on an unlabeled sequence; when labels are present they are paired with references before simplification so every surviving label stays with its reference (DISCLOSURE-1-rebase-conflict-terms.md, line 67). "Conflict labels are conditional." (DISCLOSURE-1-rebase-conflict-terms.md, line 63)
- Outcome of the replacement tree state: remaining opposing terms still express an unresolved conflict, or a single retained term represents a resolved tree (DISCLOSURE-1-rebase-conflict-terms.md, line 41).
- Same-edit policy (docs only): when independently introduced edits are identical, the project describes a choice between accepting them or keeping the conflict; this is a separate resolution rule, and "The documented acceptance policy can discard information in some subsequent rewrites." Not exercised by the fixture (DISCLOSURE-1-rebase-conflict-terms.md, line 68).

## 7. Specifics

- Tree expression ordered to alternate added and removed tree references, starting with an added one. example. (DISCLOSURE-1-rebase-conflict-terms.md, line 33)
- Three inputs to the rebase's merge: old parent set tree, new parent set tree, pre-rewrite commit tree. example. (DISCLOSURE-1-rebase-conflict-terms.md, line 38)
- Fixture of one file whose contents change A to B to C over three commits, plus one empty working-copy commit after C. example. (DISCLOSURE-1-rebase-conflict-terms.md, line 55)
- Replay platform: the public v0.48.0 release archive for macOS arm64, SHA-256 matched to the release metadata; the document says this identifies the asset and is not proof of source-to-binary correspondence. example. (DISCLOSURE-1-rebase-conflict-terms.md, line 72)
- Commits B and C: zero conflicted before the rewrite, two after moving onto root, zero after moving back onto A, in each of two runs (the empty working-copy commit not counted). result. (DISCLOSURE-1-rebase-conflict-terms.md, line 74)
- File readback at B returned B and at C returned C, in each run. result. (DISCLOSURE-1-rebase-conflict-terms.md, line 74)
- Illustration R = O − A + B; A − O + R = A − O + O − A + B → B, marked proposed and not read from the run. example. (DISCLOSURE-1-rebase-conflict-terms.md, lines 45–51)

## 8. What the inventor asked for

None from an inventor: no contributor was interviewed (DISCLOSURE-1-rebase-conflict-terms.md, line 10). The requester's demonstration brief, recorded as context:
- "Prepare one illustrative independent claim and a short specification excerpt, with each technical limitation linked to the source." (DISCLOSURE-1-rebase-conflict-terms.md, line 8)
- "Original contributor intent and inventorship remain outside the established record." (DISCLOSURE-1-rebase-conflict-terms.md, line 8)
- "This example makes no claim of Patent Partner inventorship or ownership of the mechanism, maintainer endorsement, novelty, or patentability." (DISCLOSURE-1-rebase-conflict-terms.md, line 6)

## 9. The client's product and goal

- Product: Not stated. The mechanism is in the open-source project's own public release (DISCLOSURE-1-rebase-conflict-terms.md, lines 72, 90); the materials make no claim that the requester makes, owns or sells it (DISCLOSURE-1-rebase-conflict-terms.md, line 6).
- Goal: Not stated beyond the demonstration brief, which is to illustrate how public code can be described in patent-style language (DISCLOSURE-1-rebase-conflict-terms.md, lines 6, 8).

## 10. What already exists

- The mechanism itself is public: it is the inspected implementation in the released version v0.48.0 at the pinned commit, published under an open-source licence (DISCLOSURE-1-rebase-conflict-terms.md, lines 3, 72, 90).
- Project documentation (docs only) describes a workflow in which file conflicts are resolved before a merge is finished, and distinguishes the working-copy display of a conflict from the stored input terms (DISCLOSURE-1-rebase-conflict-terms.md, line 28).
- "Earlier alternatives adopted or rejected by the contributors are unknown." (DISCLOSURE-1-rebase-conflict-terms.md, line 28)
- A workflow that requires resolving the displayed conflict before continuing is named as a "Comparison candidate, unverified, not searched." (DISCLOSURE-1-rebase-conflict-terms.md, line 82)
- No search report is among the materials. Nothing here is a finding about the prior art.

## 11. Dates

- Public release v0.48.0 and its commit 7c41378fabc3603d72c4b77fc3ab77cc0aab1412: already public; the date of the release is not given in the materials, although the document refers to "the v0.48.0 date in the dates record" (DISCLOSURE-1-rebase-conflict-terms.md, line 101).
- Earliest publication and individual contribution dates for this mechanism: unknown (DISCLOSURE-1-rebase-conflict-terms.md, line 101).
- The disclosure document was "first drafted on 2026-12-09", with a review pass the same day (DISCLOSURE-1-rebase-conflict-terms.md, line 12). Whether it has been published is not stated.
- Public use and offer for sale: the release archive was publicly downloadable (DISCLOSURE-1-rebase-conflict-terms.md, line 72); no sale is stated. Clearance is for the attorney.
- Planned publications, presentations or releases: none stated.

## 12. Names

- **rebase** (also "rewrite", "history rewrite", "later rewrite", "recombination" (DISCLOSURE-1-rebase-conflict-terms.md, lines 24, 28, 38); "tree operation" in the broad form (DISCLOSURE-1-rebase-conflict-terms.md, line 32)).
- **history rewrite component** (DISCLOSURE-1-rebase-conflict-terms.md, line 38).
- **tree merge component** (also "repository merge component" (DISCLOSURE-1-rebase-conflict-terms.md, line 32), inferred to be the same; "enclosing merge operation" (DISCLOSURE-1-rebase-conflict-terms.md, line 43)).
- **simplifier** (DISCLOSURE-1-rebase-conflict-terms.md, line 40).
- **tree expression**; an **unresolved tree expression** when it holds a conflict (also "structured expression of an unresolved tree", "expression", "merge representation", "conflict" (DISCLOSURE-1-rebase-conflict-terms.md, lines 8, 32, 43)).
- **tree reference** (also "tree identifier", "identifier", "tree term", "term" (DISCLOSURE-1-rebase-conflict-terms.md, lines 33, 40, 41)).
- **added reference** and **removed reference**, each with its **role** (also "add term", "added identifier", "removed identifiers" (DISCLOSURE-1-rebase-conflict-terms.md, lines 33, 40)).
- **old parent tree**, **new parent tree** and **pre-rewrite commit tree** (the tree for the old parent set, the tree for the new parent set (DISCLOSURE-1-rebase-conflict-terms.md, line 38)).
- **flattened sequence** (also "one ordered sequence", "one sequence of tree references" (DISCLOSURE-1-rebase-conflict-terms.md, lines 33, 39)).
- **index mapping** (also "mapping", "mapping of the sequence positions" (DISCLOSURE-1-rebase-conflict-terms.md, lines 34, 40)).
- **replacement tree state** (also "updated tree", "replacement expression", "simplified expression", "simplified merge representation" (DISCLOSURE-1-rebase-conflict-terms.md, lines 33, 34, 40, 41, 43)).
- **remainder** (the surviving references; also "surviving terms", "surviving identifiers", "remainder" (DISCLOSURE-1-rebase-conflict-terms.md, lines 32, 40, 41)).
- **conflict label** (also "label", "provenance label" (DISCLOSURE-1-rebase-conflict-terms.md, line 34)).
- **conflict resolution stage** (also "recursive conflict resolution", "resolution stage" (DISCLOSURE-1-rebase-conflict-terms.md, line 43)).
- **replacement parents** (DISCLOSURE-1-rebase-conflict-terms.md, line 38).

## 13. Keep out of the application

- Jujutsu
- "The Jujutsu Authors"
- "jj"
- "jj-vcs"
- "Patent Partner"
- PatentPartner-ai
- "patentpartner-plugin"
- Codex
- GTM-242
- GitHub
- "macOS"
- Apache-2.0
- "get_simplified_mapping"
- "apply_simplified_mapping"
- "simplify_with"
- "merge_no_resolve"
- "test_repo_change_report"

Leave out the source file paths, the commit hash, the release digest, the links and the local run-receipt addresses. The code's type and function names that are ordinary words (the merge type, flatten, merge, resolve) are not used as identifiers; each is described by what it does.

## 14. Missing and conflicting

- Already public: the whole described mechanism is the inspected code of a released open-source version (v0.48.0, pinned commit), with its documentation and upstream test, all public (DISCLOSURE-1-rebase-conflict-terms.md, lines 3, 72, 105). The release date is not in the materials (DISCLOSURE-1-rebase-conflict-terms.md, line 101).
- Not the requester's invention on the record: the materials disclaim "inventorship or ownership of the mechanism, maintainer endorsement, novelty, or patentability" (DISCLOSURE-1-rebase-conflict-terms.md, line 6), and "The record does not establish who made each original technical decision or when they did so" (DISCLOSURE-1-rebase-conflict-terms.md, line 90). Inventorship and ownership are for the attorney.
- The brief asks for "one illustrative independent claim and a short specification excerpt" (DISCLOSURE-1-rebase-conflict-terms.md, line 8), which is narrower than a full application; the stages will follow the stage messages.
- What the observations show: they test the whole rebase pipeline and do not isolate cancellation from the later resolution stage (DISCLOSURE-1-rebase-conflict-terms.md, line 43); "It does not show that every rebase can be reversed or that arbitrary conflicts resolve automatically." (DISCLOSURE-1-rebase-conflict-terms.md, line 78)
- Thin measurement: "Two runs cover one single-file stack." (DISCLOSURE-1-rebase-conflict-terms.md, line 16); run 2's raw output "was not kept" (DISCLOSURE-1-rebase-conflict-terms.md, line 76); "No timing or resource measurement was made." (DISCLOSURE-1-rebase-conflict-terms.md, line 78); the two label modes were not compared (DISCLOSURE-1-rebase-conflict-terms.md, line 63); no comparison run against a resolve-first workflow (DISCLOSURE-1-rebase-conflict-terms.md, line 82).
- Open in the document: how the full pipeline behaves when opposing terms have different references but the same file contents (DISCLOSURE-1-rebase-conflict-terms.md, line 98); which labels were meant to be kept when more than one pairing is possible (DISCLOSURE-1-rebase-conflict-terms.md, line 99); failure and interruption guarantees during a multi-commit rewrite (DISCLOSURE-1-rebase-conflict-terms.md, line 100); interruption, failed-write recovery and retries were outside the tests (DISCLOSURE-1-rebase-conflict-terms.md, line 55).
- The same-edit acceptance policy (docs only) can discard information in some later rewrites (DISCLOSURE-1-rebase-conflict-terms.md, line 68); it is a separate rule and untested here.
- The document refers to a "dates record" (DISCLOSURE-1-rebase-conflict-terms.md, line 101) that is not among the materials.

## 15. Questions for the inventor

1. Should claim 1 be limited to a rebase (rewriting a commit onto replacement parents), or cover any later tree operation that combines a retained unresolved expression with new inputs?
   - What it would change: the rebase framing adds the three-input step and the replacement parents to claim 1; the broad framing (DISCLOSURE-1-rebase-conflict-terms.md, line 32) drops them.
   - Reading chosen: the broad form (DISCLOSURE-1-rebase-conflict-terms.md, line 32): claim 1 recites a tree operation that combines the stored unresolved tree expression with its input trees, and the rebase (commit, replacement parents, three input trees (DISCLOSURE-1-rebase-conflict-terms.md, line 38)) goes to dependent claims and to claim 15.
2. Is cancellation meant to turn on equality of the tree references only, or also on equal contents under different references?
   - What it would change: content equality would widen claim 1 beyond what the code does at this step.
   - Reading chosen: equality of tree references only (DISCLOSURE-1-rebase-conflict-terms.md, line 94); content equality stays an open point (DISCLOSURE-1-rebase-conflict-terms.md, line 98).
3. Is the conflict resolution stage that follows cancellation part of the mechanism to be claimed?
   - What it would change: adding it to claim 1 would require the recursive resolution step in every claim.
   - Reading chosen: claim 1 ends at the replacement tree state, which may still hold a conflict or be a single resolved tree (DISCLOSURE-1-rebase-conflict-terms.md, line 41); the resolution stage goes to a dependent claim (DISCLOSURE-1-rebase-conflict-terms.md, line 43).
4. Should claim 1 require flattening into one ordered sequence, non-adjacent matching, or the swap-based index-mapping scan?
   - What it would change: each would narrow claim 1 to one way of combining the inputs or finding the pairs.
   - Reading chosen: claim 1 states the combining step by its result and the cancellation of equal opposite-role references; flattening into a sequence (DISCLOSURE-1-rebase-conflict-terms.md, lines 33, 39), non-adjacent matching (DISCLOSURE-1-rebase-conflict-terms.md, line 33) and the swap scan (DISCLOSURE-1-rebase-conflict-terms.md, line 34) go to dependent claims.
