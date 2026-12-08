# Branch Context

This independent teaching companion examines finite input tracking in an authored branch language. Its source context is Nick Merlino's public reverse-engineering curriculum, not a research algorithm or an assignment to complete.

The frozen cohort contains 728 unique eight-node programs after deduplicating 864 generating contexts. Each has an immutable five-bit input, six tests and two terminal labels. Executing every input yields 23,296 concrete paths and 93,184 true (input,node) pairs among 186,368 possible pairs. No real binary, ISA, disassembler, vulnerability, model or network operation is used.

The interval control admitted 67,104 false-positive pairs and no false negatives. The exact bitset method removed all 67,104, improving 724 programs and tying four, with no worsened program. Both the bitset method and the concrete strong control had zero false-positive or false-negative pairs in this finite cohort. The path-insensitive baseline admitted 93,184 false-positive pairs. These denominators are input-node memberships, not security detection rates or a natural program distribution.

Whole-node reachability was also affected: the interval control marked 426 program-node instances reachable even though no concrete input reached them; the path-insensitive baseline marked 520. The exact set and concrete methods had none. A program can still have false input memberships without having an entirely false reachable node.

Case 1 makes the loss visible. At node 1, the actual feasible inputs are the 16 even values from 0 to 30. Their interval hull admits every value from 0 through 30, including input 1. Input 1 actually follows nodes 0 → 2 → 5 → 6 and never visits node 1. Preserving the set excludes that input. This is an example of an established finite-domain analysis technique, with no novelty claim.

The work counts are deliberately separate. Across the cohort, the interval method evaluated 116,672 input predicates; concrete execution evaluated 69,888. The bitset method performed 60,160 truth-mask construction evaluations and 15,808 declared bitset operations, with 5,744 nonempty transfers. The path-insensitive method made 8,736 successor visits. Adding these unequal primitives into a “speedup” would be misleading. No matched runtime, hardware cost or scalability result is claimed. Concrete enumeration is a useful and affordable control for this tiny domain.

All graphs are acyclic and inputs never change. The bitset domain is exactly the full 32-input universe; its finite exactness is expected from those assumptions. The study does not establish correctness for mutable registers, loops, memory aliasing, indirect branches or real instruction decoding. There are no student participants or measured learning outcomes. It does not reproduce a syllabus experiment, because the syllabus contains no such experiment.

The source syllabus and all nine page renders were read before design. Protocol, inputs and source ledger were committed before implementation and scoring as 9a2a4228562948ed275aadebc4587095f91992e5. Separately written arithmetic-bit predicates and ordinary-set propagation checked every record, all 23,296 concrete paths and all possible pair memberships. Seven analytic fixtures, 12 invalid inputs and eight planted corruptions passed. A clean second local run matched all 729 scientific files byte for byte. The checker shares Python and the declared language assumptions; fresh Linux reproduction and deployment checks are separate pending tasks until observed.

Sources: https://infosec.cs.umass.edu/564cybereffects ; https://drive.google.com/file/d/1G6QIl5Dcy8ERak2__gOBL3lL8Ygk9RMC/view . No source assignment solutions or capstone implementations are included.
