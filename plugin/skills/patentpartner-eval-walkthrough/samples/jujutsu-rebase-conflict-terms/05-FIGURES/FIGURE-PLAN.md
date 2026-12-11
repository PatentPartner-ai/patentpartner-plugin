# Figure plan

Seven templated sheets (FIG. 1, FIGS. 2A to 2E and FIG. 3) and two supplemental attorney-drawn placeholders (FIG. 4 and FIG. 5).

## Figures

- FIG. 1 is a diagram of an example environment associated with cancelling opposing references in unresolved tree expressions.
- FIG. 2A is a diagram of an example implementation associated with cancelling opposing references in unresolved tree expressions.
- FIG. 2B is a diagram of an example implementation associated with cancelling opposing references in unresolved tree expressions.
- FIG. 2C is a diagram of an example implementation associated with cancelling opposing references in unresolved tree expressions.
- FIG. 2D is a diagram of an example implementation associated with cancelling opposing references in unresolved tree expressions.
- FIG. 2E is a diagram of an example implementation associated with cancelling opposing references in unresolved tree expressions.
- FIG. 3 is a flowchart of an example process associated with cancelling opposing references in unresolved tree expressions.

## FIG. 1: environment 100 (pg-environment-core v5)

The house environment sheet. The computer system 102 carries out the operations. It holds the processor 104, the memory 106 and the network interface 110, all joined by the interconnect 112. The instructions 108 are in the memory 106. The network interface 110 connects to the network 114, which reaches the user device 116. The materials name no network, user device, network interface or interconnect; these are the sheet's own parts and are marked "not claimed".

| Numeral | Name | Kind |
|---|---|---|
| 100 | environment | figure |
| 102 | computer system | thing |
| 104 | processor | thing |
| 106 | memory | thing |
| 108 | instructions | thing |
| 110 | network interface | thing |
| 112 | interconnect | thing |
| 114 | network | thing |
| 116 | user device | thing |

Arrows: 104 -> 112; 106 -> 112; 110 -> 112; 110 -> 114; 114 -> 116.

## FIG. 2A: example implementation 200 (fig2-callout-2-attached-2-ops v5)

The computer system 102 obtains the stored unresolved tree expression 204, which holds added tree references and removed tree references (operation 202). It then receives the input trees 208 of a tree operation (operation 206). In the rebase example of claims 2, 9 and 15, the tree operation is a rebase of a commit, and the commit and its trees are shown on FIG. 4.

| Numeral | Name | Kind |
|---|---|---|
| 200 | example implementation | figure |
| 102 | computer system | thing |
| 202 | Obtain tree expression | operation |
| 204 | unresolved tree expression | thing |
| 206 | Receive input trees | operation |
| 208 | input trees | thing |

## FIG. 2B: example implementation 200, continued (fig2-callout-2-attached-2-ops v5)

The computer system 102 combines the unresolved tree expression 204 with the input trees 208 to produce the combined tree references 212, each with an added role or a removed role (operation 210). In claims 3, 8 and 16 the combining is a flattening into a flattened sequence, shown on FIG. 5. In claims 5, 11 and 15, the computer system then obtains the conflict labels 216 that correspond to the combined tree references 212 (operation 214).

| Numeral | Name | Kind |
|---|---|---|
| 200 | example implementation | figure |
| 102 | computer system | thing |
| 210 | Combine input trees | operation |
| 212 | combined tree references | thing |
| 214 | Obtain conflict labels | operation |
| 216 | conflict labels | thing |

## FIG. 2C: example implementation 200, continued (fig2-callout-1-attached-2-ops v4)

In claim 14, the computer system 102 generates the index mapping 220 of positions of the flattened sequence (operation 218). The source starts this mapping before any comparison is made. The computer system then determines that, among the combined tree references 212, a first tree reference with the added role equals a second tree reference with the removed role (operation 222). This is an equality test with no named limit, so the operation's own label carries it.

| Numeral | Name | Kind |
|---|---|---|
| 200 | example implementation | figure |
| 102 | computer system | thing |
| 218 | Generate index mapping | operation |
| 220 | index mapping | thing |
| 222 | Determine equal references | operation |

## FIG. 2D: example implementation 200, continued (fig2-callout-2-attached-2-ops v5)

In response to the determination of operation 222, the computer system 102 selects the remainder 226 of the combined tree references, leaving out the first and second tree references (operation 224). It then constructs the replacement tree state 230 from the remainder 226 (operation 228).

| Numeral | Name | Kind |
|---|---|---|
| 200 | example implementation | figure |
| 102 | computer system | thing |
| 224 | Select remainder | operation |
| 226 | remainder | thing |
| 228 | Construct tree state | operation |
| 230 | replacement tree state | thing |

## FIG. 2E: example implementation 200, continued (fig2-callout-1-attached-2-ops v4)

In claims 5, 11 and 15, the computer system 102 keeps in the replacement tree state 230 each conflict label that corresponds to a tree reference of the remainder (operation 232). In claims 7, 8 and 19, it performs conflict resolution on the replacement tree state 230 (operation 234). The replacement tree state 230 is attached to operation 232, the operation nearest the system; operation 234 acts on the same box, which appears on this sheet once.

| Numeral | Name | Kind |
|---|---|---|
| 200 | example implementation | figure |
| 102 | computer system | thing |
| 232 | Retain conflict labels | operation |
| 230 | replacement tree state | thing |
| 234 | Perform conflict resolution | operation |

## FIG. 3: process 300 (pg-fig3-flowchart-6-step v4)

Process 300 is the flowchart of method claim 1: one box for each of its six steps, in claim order. Step 350 follows step 340 because claim 1 performs the selecting in response to the determination of step 340. The source's other case, an added reference with no match (DISCLOSURE-1-rebase-conflict-terms.md, line 40), is not claimed and is not drawn.

| Numeral | Name | Kind |
|---|---|---|
| 300 | process | figure |
| 310 | Obtain tree expression | step |
| 320 | Receive input trees | step |
| 330 | Combine input trees | step |
| 340 | Determine equal references | step |
| 350 | Select remainder | step |
| 360 | Construct tree state | step |

The directed arrows are declared in the Topology table below.

## Numerals

| Numeral | Name | Kind | First on | Also on | Claims |
|---|---|---|---|---|---|
| 100 | environment | figure | FIG. 1 | none | not claimed |
| 102 | computer system | thing | FIG. 1 | FIG. 2A, FIG. 2B, FIG. 2C, FIG. 2D, FIG. 2E | 1, 8, 15 |
| 104 | processor | thing | FIG. 1 | none | 8, 15 |
| 106 | memory | thing | FIG. 1 | none | 8, 15 |
| 108 | instructions | thing | FIG. 1 | none | 8, 15 |
| 110 | network interface | thing | FIG. 1 | none | not claimed |
| 112 | interconnect | thing | FIG. 1 | none | not claimed |
| 114 | network | thing | FIG. 1 | none | not claimed |
| 116 | user device | thing | FIG. 1 | none | not claimed |
| 200 | example implementation | figure | FIG. 2A | FIG. 2B, FIG. 2C, FIG. 2D, FIG. 2E | not claimed |
| 202 | Obtain tree expression | operation | FIG. 2A | none | 1, 8, 15 |
| 204 | unresolved tree expression | thing | FIG. 2A | none | 1, 2, 8, 9, 13, 15 |
| 206 | Receive input trees | operation | FIG. 2A | none | 1, 2, 8, 9, 15 |
| 208 | input trees | thing | FIG. 2A | none | 1, 2, 8, 9, 15 |
| 210 | Combine input trees | operation | FIG. 2B | none | 1, 3, 8, 15, 16 |
| 212 | combined tree references | thing | FIG. 2B | none | 1, 3, 5, 8, 11, 15, 16 |
| 214 | Obtain conflict labels | operation | FIG. 2B | none | 5, 11, 15 |
| 216 | conflict labels | thing | FIG. 2B | none | 5, 11, 15, 20 |
| 218 | Generate index mapping | operation | FIG. 2C | none | 14 |
| 220 | index mapping | thing | FIG. 2C | none | 14 |
| 222 | Determine equal references | operation | FIG. 2C | none | 1, 4, 8, 10, 15, 17, 20 |
| 224 | Select remainder | operation | FIG. 2D | none | 1, 8, 14, 15 |
| 226 | remainder | thing | FIG. 2D | none | 1, 5, 6, 8, 11, 12, 14, 15, 18 |
| 228 | Construct tree state | operation | FIG. 2D | none | 1, 8, 15 |
| 230 | replacement tree state | thing | FIG. 2D | FIG. 2E | 1, 5, 6, 7, 8, 11, 12, 15, 18, 19 |
| 232 | Retain conflict labels | operation | FIG. 2E | none | 5, 11, 15 |
| 234 | Perform conflict resolution | operation | FIG. 2E | none | 7, 8, 19 |
| 300 | process | figure | FIG. 3 | none | 1 |
| 310 | Obtain tree expression | step | FIG. 3 | none | 1 |
| 320 | Receive input trees | step | FIG. 3 | none | 1 |
| 330 | Combine input trees | step | FIG. 3 | none | 1 |
| 340 | Determine equal references | step | FIG. 3 | none | 1 |
| 350 | Select remainder | step | FIG. 3 | none | 1 |
| 360 | Construct tree state | step | FIG. 3 | none | 1 |

## Coverage

| Claim | Thing, step or relationship | Figure | Numeral |
|---|---|---|---|
| 8 | a computer system | 1 | 102 |
| 8, 15 | one or more processors | 1 | 104 |
| 8 | one or more memories storing instructions | 1 | 106, 108 |
| 15 | one or more non-transitory computer-readable storage media collectively storing instructions; memory 106 is the sheet's word; the claim term is longer than its slot | 1 | 106, 108 |
| 1, 8, 15 | obtaining a stored unresolved tree expression comprising added tree references and removed tree references | 2A; 3 | 202, 204; 310 |
| 1, 8, 15 | receiving one or more input trees of a tree operation | 2A; 3 | 206, 208; 320 |
| 2, 9, 15 | wherein the tree operation is a rebase of a commit onto one or more replacement parents that combines an old parent tree of the commit, a new parent tree of the one or more replacement parents, and a commit tree of the commit, and wherein the unresolved tree expression is one of the old parent tree, the new parent tree, or the commit tree (attorney-drawn placeholder) | 2A; 4 | under 206; 402, 404, 406, 408, 410, 412 |
| 13 | wherein the unresolved tree expression is the commit tree and results from an earlier rewrite of the commit (attorney-drawn placeholder) | 2A; 4 | 204; 410 |
| 1, 8, 15 | combining the unresolved tree expression with the one or more input trees to produce combined tree references that include the added tree references and the removed tree references, each combined tree reference having an added role or a removed role (attorney-drawn placeholder) | 2B; 3; 5 | 210, 212; 330; 502, 504 |
| 3, 8, 16 | wherein combining the unresolved tree expression with the one or more input trees comprises flattening the unresolved tree expression and the one or more input trees into a flattened sequence of the combined tree references (attorney-drawn placeholder) | 2B; 5 | under 210; 520 |
| 5, 11, 15 | obtaining conflict labels that correspond to the combined tree references (attorney-drawn placeholder) | 2B; 5 | 214, 216; 512-1, 512-4 |
| 14 | generating an index mapping of positions of the flattened sequence (attorney-drawn placeholder) | 2C; 5 | 218, 220; 514, 516-1, 516-4 |
| 1, 8, 15 | determining that, among the combined tree references, a first tree reference having the added role is equal to a second tree reference having the removed role (attorney-drawn placeholder) | 2C; 3; 5 | 222; 340; 506, 510 |
| 4, 10, 17 | wherein one or more other tree references of the flattened sequence are positioned between the first tree reference and the second tree reference (attorney-drawn placeholder) | 2C; 5 | under 222; 508-1, 508-2 |
| 20 | wherein determining that the first tree reference is equal to the second tree reference is independent of the conflict labels | 2C | under 222 |
| 1, 8, 15 | in response to determining that the first tree reference is equal to the second tree reference, selecting a remainder of the combined tree references that excludes the first tree reference and the second tree reference | 2D; 3 | 224, 226; 350 |
| 14 | wherein selecting the remainder comprises: deleting a position of the first tree reference and a position of the second tree reference from the index mapping; and reading the remainder from the flattened sequence through the index mapping (attorney-drawn placeholder) | 2D; 5 | under 224; 514, 516-1, 516-4, 518 |
| 1, 8, 15 | constructing a replacement tree state from the remainder | 2D; 3 | 228, 230; 360 |
| 6, 12, 18 | wherein the remainder consists of a single tree reference, and wherein the replacement tree state is a resolved tree represented by the single tree reference | 2D | under 228 |
| 5, 11, 15 | retaining, in the replacement tree state, each conflict label that corresponds to a tree reference of the remainder | 2E | 232, 230 |
| 7, 8, 19 | performing conflict resolution on the replacement tree state | 2E | 234, 230 |

## Supplemental figures

### FIG. 4: rebase example 400

FIG. 4 is a diagram of an example rebase of a commit onto one or more replacement parents, showing the trees the rebase combines.

View kind: block diagram of a commit, its trees and the rebase that combines them. No source picture; drawn from DISCLOSURE-1-rebase-conflict-terms.md, lines 24, 38 and 39.
Delivery: attorney-drawn placeholder

Layout: the commit 402 is at the left. Above it is the old parent tree 406, joined to the commit 402 by a plain line (the tree of the commit's old parents). Below it is the commit tree 410, joined to the commit 402 by a plain line. At the right are the replacement parents 404, with the new parent tree 408 below them, joined by a plain line. In the middle is the rebase 412, one box labeled "rebase". Arrows run from 406, 408 and 410 into the rebase 412, the three inputs the source names. Plain lines join the commit 402 and the replacement parents 404 to the rebase 412, the commit and the parents it is rebased onto (line 38). The commit tree 410 carries the note "unresolved tree expression, left by an earlier rewrite" (claim 13). The 400 lead line is an arrow to the diagram as a whole.

| Numeral | Name | FIG. 2 ref | Claims |
|---|---|---|---|
| 400 | rebase example |  | 2, 9, 15 |
| 402 | commit |  | 2, 9, 13, 15 |
| 404 | replacement parents |  | 2, 9, 15 |
| 406 | old parent tree | 208 input trees | 2, 9, 15 |
| 408 | new parent tree | 208 input trees | 2, 9, 15 |
| 410 | commit tree | 204 unresolved tree expression | 2, 9, 13, 15 |
| 412 | rebase |  | 2, 9, 15 |

Lines: 402 - 406; 402 - 410; 404 - 408; 402 - 412; 404 - 412.
Arrows: 406 -> 412; 408 -> 412; 410 -> 412.

### FIG. 5: data structure example 500

FIG. 5 is a diagram of an example flattened sequence of combined tree references, with its conflict labels and index mapping, before and after a matched pair is removed.

View kind: data structure, before and after. No source picture; drawn from DISCLOSURE-1-rebase-conflict-terms.md, lines 33, 34, 39, 40 and 41. The four positions and their order are an illustration only; the source gives no count.
Delivery: attorney-drawn placeholder

Layout, top (before): the flattened sequence 520, four boxes left to right. The first box is the first tree reference 506; the second and third are the other tree references 508-1 and 508-2; the fourth is the second tree reference 510. The roles follow the source's alternation, starting with an added one (line 33): 506 added, 508-1 removed, 508-2 added, 510 removed. Each box shows its role as the word "added" or "removed". The lead line of the added role 502 lands on the word "added" in 506, and the lead line of the removed role 504 lands on the word "removed" in 510. Under each box is its conflict label, 512-1 to 512-4, with one bracket 512 for the conflict labels. Under the conflict labels is the index mapping 514, with positions 516-1 to 516-4, one per box. A curved line joins 506 and 510 and is labeled "equal".

Layout, bottom (after): the index mapping 514 holds only positions 516-2 and 516-3, because positions 516-1 and 516-4 have been deleted. Above these positions are the tree references they read, 508-1 and 508-2, with their conflict labels 512-2 and 512-3. One bracket, 518, marks those tree references as the remainder. Read in this order, the remainder starts with a removed reference, so it is not an alternating expression that starts with an added one. It is drawn as a remainder that still holds opposing references, which can still express an unresolved conflict (line 41). It illustrates only the deletion through the mapping. The equality test compares only the tree references, not the conflict labels (claim 20); the specification states this, and the figure does not draw it. The 500 lead line is an arrow to the diagram as a whole.

| Numeral | Name | FIG. 2 ref | Claims |
|---|---|---|---|
| 500 | data structure example |  | 3, 8, 16 |
| 502 | added role |  | 1, 8, 15 |
| 504 | removed role |  | 1, 8, 15 |
| 506 | first tree reference |  | 1, 4, 8, 10, 14, 15, 17 |
| 508-1 | other tree reference |  | 4, 10, 17 |
| 508-2 | other tree reference |  | 4, 10, 17 |
| 510 | second tree reference |  | 1, 4, 8, 10, 14, 15, 17 |
| 512 | conflict labels | 216 conflict labels | 5, 11, 15 |
| 512-1 | conflict label |  | 5, 11, 15 |
| 512-2 | conflict label |  | 5, 11, 15 |
| 512-3 | conflict label |  | 5, 11, 15 |
| 512-4 | conflict label |  | 5, 11, 15 |
| 514 | index mapping | 220 index mapping | 14 |
| 516-1 | position |  | 14 |
| 516-2 | position |  | 14 |
| 516-3 | position |  | 14 |
| 516-4 | position |  | 14 |
| 518 | remainder | 226 remainder | 1, 14 |
| 520 | flattened sequence |  | 3, 4, 8, 10, 14, 16, 17 |

## Topology

| Figure | From | To | Condition | Message |
|---|---|---|---|---|
| FIG. 3 | 310 | 320 | (blank) | (blank) |
| FIG. 3 | 320 | 330 | (blank) | (blank) |
| FIG. 3 | 330 | 340 | (blank) | (blank) |
| FIG. 3 | 340 | 350 | (blank) | (blank) |
| FIG. 3 | 350 | 360 | (blank) | (blank) |

## Templates

| Sheet | Figure | Template | Revision |
|---|---|---|---|
| 1 | FIG. 1 | pg-environment-core | v5 |
| 2 | FIG. 2A | fig2-callout-2-attached-2-ops | v5 |
| 3 | FIG. 2B | fig2-callout-2-attached-2-ops | v5 |
| 4 | FIG. 2C | fig2-callout-1-attached-2-ops | v4 |
| 5 | FIG. 2D | fig2-callout-2-attached-2-ops | v5 |
| 6 | FIG. 2E | fig2-callout-1-attached-2-ops | v4 |
| 7 | FIG. 3 | pg-fig3-flowchart-6-step | v4 |

### FIG. 1 · pg-environment-core v5

| Role | Value |
|---|---|
| fig_suffix | 1 |
| overall_ref | 100 |
| client_ref | (blank) |
| sheet_number | 1/7 |
| system_label | computer system |
| system_ref | 102 |
| processor_label | processor |
| processor_ref | 104 |
| memory_label | memory |
| memory_ref | 106 |
| network_interface_label | network interface |
| network_interface_ref | 110 |
| instructions_label | instructions |
| instructions_ref | 108 |
| network_label | network |
| network_ref | 114 |
| user_device_label | user device |
| user_device_ref | 116 |
| interconnect_ref | 112 |
| interconnect_label | interconnect |

### FIG. 2A · fig2-callout-2-attached-2-ops v5

| Role | Value |
|---|---|
| client_ref | (blank) |
| sheet_number | 2/7 |
| system_label | computer system |
| system_ref | 102 |
| fig_suffix | 2A |
| figure_ref | 200 |
| operation | Obtain tree expression |
| operation_ref | 202 |
| component | unresolved tree expression |
| component_ref | 204 |
| operation_2 | Receive input trees |
| operation_2_ref | 206 |
| component_2 | input trees |
| component_2_ref | 208 |

### FIG. 2B · fig2-callout-2-attached-2-ops v5

| Role | Value |
|---|---|
| client_ref | (blank) |
| sheet_number | 3/7 |
| system_label | computer system |
| system_ref | 102 |
| fig_suffix | 2B |
| figure_ref | 200 |
| operation | Combine input trees |
| operation_ref | 210 |
| component | combined tree references |
| component_ref | 212 |
| operation_2 | Obtain conflict labels |
| operation_2_ref | 214 |
| component_2 | conflict labels |
| component_2_ref | 216 |

### FIG. 2C · fig2-callout-1-attached-2-ops v4

| Role | Value |
|---|---|
| client_ref | (blank) |
| sheet_number | 4/7 |
| fig_suffix | 2C |
| figure_ref | 200 |
| operation | Generate index mapping |
| operation_ref | 218 |
| system_label | computer system |
| system_ref | 102 |
| component | index mapping |
| component_ref | 220 |
| operation_2 | Determine equal references |
| operation_2_ref | 222 |

### FIG. 2D · fig2-callout-2-attached-2-ops v5

| Role | Value |
|---|---|
| client_ref | (blank) |
| sheet_number | 5/7 |
| system_label | computer system |
| system_ref | 102 |
| fig_suffix | 2D |
| figure_ref | 200 |
| operation | Select remainder |
| operation_ref | 224 |
| component | remainder |
| component_ref | 226 |
| operation_2 | Construct tree state |
| operation_2_ref | 228 |
| component_2 | replacement tree state |
| component_2_ref | 230 |

### FIG. 2E · fig2-callout-1-attached-2-ops v4

| Role | Value |
|---|---|
| client_ref | (blank) |
| sheet_number | 6/7 |
| fig_suffix | 2E |
| figure_ref | 200 |
| operation | Retain conflict labels |
| operation_ref | 232 |
| system_label | computer system |
| system_ref | 102 |
| component | replacement tree state |
| component_ref | 230 |
| operation_2 | Perform conflict resolution |
| operation_2_ref | 234 |

### FIG. 3 · pg-fig3-flowchart-6-step v4

| Role | Value |
|---|---|
| step_1 | Obtain tree expression |
| step_1_ref | 310 |
| step_2 | Receive input trees |
| step_2_ref | 320 |
| step_3 | Combine input trees |
| step_3_ref | 330 |
| step_4 | Determine equal references |
| step_4_ref | 340 |
| step_5 | Select remainder |
| step_5_ref | 350 |
| step_6 | Construct tree state |
| step_6_ref | 360 |
| fig_suffix | 3 |
| figure_ref | 300 |
| client_ref | (blank) |
| sheet_number | 7/7 |
