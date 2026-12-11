1. A computer-implemented method comprising:
    obtaining a stored unresolved tree expression comprising added tree references and removed tree references;
    receiving one or more input trees of a tree operation;
    combining the unresolved tree expression with the one or more input trees to produce combined tree references that include the added tree references and the removed tree references, each combined tree reference having an added role or a removed role;
    determining that, among the combined tree references, a first tree reference having the added role is equal to a second tree reference having the removed role;
    in response to determining that the first tree reference is equal to the second tree reference, selecting a remainder of the combined tree references that excludes the first tree reference and the second tree reference; and
    constructing a replacement tree state from the remainder.

2. The computer-implemented method of claim 1, wherein the tree operation is a rebase of a commit onto one or more replacement parents that combines an old parent tree of the commit, a new parent tree of the one or more replacement parents, and a commit tree of the commit, and wherein the unresolved tree expression is one of the old parent tree, the new parent tree, or the commit tree.

3. The computer-implemented method of claim 1, wherein combining the unresolved tree expression with the one or more input trees comprises flattening the unresolved tree expression and the one or more input trees into a flattened sequence of the combined tree references.

4. The computer-implemented method of claim 3, wherein one or more other tree references of the flattened sequence are positioned between the first tree reference and the second tree reference.

5. The computer-implemented method of claim 1, further comprising:
    obtaining conflict labels that correspond to the combined tree references; and
    retaining, in the replacement tree state, each conflict label that corresponds to a tree reference of the remainder.

6. The computer-implemented method of claim 1, wherein the remainder consists of a single tree reference, and wherein the replacement tree state is a resolved tree represented by the single tree reference.

7. The computer-implemented method of claim 1, further comprising performing conflict resolution on the replacement tree state.

8. A computer system comprising:
    one or more processors; and
    one or more memories storing instructions that, when executed by the one or more processors, cause the computer system to perform operations comprising:
        obtaining a stored unresolved tree expression comprising added tree references and removed tree references;
        receiving one or more input trees of a tree operation;
        combining the unresolved tree expression with the one or more input trees to produce combined tree references that include the added tree references and the removed tree references, each combined tree reference having an added role or a removed role, wherein combining the unresolved tree expression with the one or more input trees comprises flattening the unresolved tree expression and the one or more input trees into a flattened sequence of the combined tree references;
        determining that, among the combined tree references, a first tree reference having the added role is equal to a second tree reference having the removed role;
        in response to determining that the first tree reference is equal to the second tree reference, selecting a remainder of the combined tree references that excludes the first tree reference and the second tree reference;
        constructing a replacement tree state from the remainder; and
        performing conflict resolution on the replacement tree state.

9. The computer system of claim 8, wherein the tree operation is a rebase of a commit onto one or more replacement parents that combines an old parent tree of the commit, a new parent tree of the one or more replacement parents, and a commit tree of the commit, and wherein the unresolved tree expression is one of the old parent tree, the new parent tree, or the commit tree.

10. The computer system of claim 8, wherein one or more other tree references of the flattened sequence are positioned between the first tree reference and the second tree reference.

11. The computer system of claim 8, wherein the operations further comprise:
    obtaining conflict labels that correspond to the combined tree references; and
    retaining, in the replacement tree state, each conflict label that corresponds to a tree reference of the remainder.

12. The computer system of claim 8, wherein the remainder consists of a single tree reference, and wherein the replacement tree state is a resolved tree represented by the single tree reference.

13. The computer system of claim 9, wherein the unresolved tree expression is the commit tree and results from an earlier rewrite of the commit.

14. The computer system of claim 8, wherein the operations further comprise generating an index mapping of positions of the flattened sequence, wherein selecting the remainder comprises:
    deleting a position of the first tree reference and a position of the second tree reference from the index mapping; and
    reading the remainder from the flattened sequence through the index mapping.

15. A computer program product comprising one or more non-transitory computer-readable storage media collectively storing instructions that, when executed by one or more processors, cause the one or more processors to perform operations comprising:
    obtaining a stored unresolved tree expression comprising added tree references and removed tree references;
    receiving one or more input trees of a tree operation, wherein the tree operation is a rebase of a commit onto one or more replacement parents that combines an old parent tree of the commit, a new parent tree of the one or more replacement parents, and a commit tree of the commit, and wherein the unresolved tree expression is one of the old parent tree, the new parent tree, or the commit tree;
    combining the unresolved tree expression with the one or more input trees to produce combined tree references that include the added tree references and the removed tree references, each combined tree reference having an added role or a removed role;
    obtaining conflict labels that correspond to the combined tree references;
    determining that, among the combined tree references, a first tree reference having the added role is equal to a second tree reference having the removed role;
    in response to determining that the first tree reference is equal to the second tree reference, selecting a remainder of the combined tree references that excludes the first tree reference and the second tree reference;
    constructing a replacement tree state from the remainder; and
    retaining, in the replacement tree state, each conflict label that corresponds to a tree reference of the remainder.

16. The computer program product of claim 15, wherein combining the unresolved tree expression with the one or more input trees comprises flattening the unresolved tree expression and the one or more input trees into a flattened sequence of the combined tree references.

17. The computer program product of claim 16, wherein one or more other tree references of the flattened sequence are positioned between the first tree reference and the second tree reference.

18. The computer program product of claim 15, wherein the remainder consists of a single tree reference, and wherein the replacement tree state is a resolved tree represented by the single tree reference.

19. The computer program product of claim 15, wherein the operations further comprise performing conflict resolution on the replacement tree state.

20. The computer program product of claim 15, wherein determining that the first tree reference is equal to the second tree reference is independent of the conflict labels.
