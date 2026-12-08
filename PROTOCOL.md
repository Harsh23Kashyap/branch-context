# Prospective protocol: Branch Context

## Purpose and claim boundary
Create an independently evaluated teaching companion to Merlino's reverse-engineering curriculum. The question is whether preserving the set of feasible inputs at each branch removes false reachability introduced by interval hulls. This is an authored engineering study, not reproduction of a syllabus algorithm or an instructor's reported result. It neither solves the published capstone nor executes binary code.

## Frozen language and cohort
Programs are acyclic graphs with eight nodes, an immutable input x in {0,…,31}, six conditional nodes and two terminal labels. A conditional tests (x AND mask)==value and follows its yes or no successor. The input never changes. No memory, instruction decoding, loops, system calls, networking or actual binary loading exists.

Generate all candidate contexts from masks A,B in {1,3,5,7,15,31}; values a in {0,A}, b in {0,B}; C in {A OR B, (A AND B) if nonzero else 1, 31}; c in {0,C}. Nodes:
0: test A,a → yes1/no2
1: test B,b → yes3/no4
2: test B,b → yes4/no5
3: test A,a → yes6/no7
4: test C,c → yes6/no7
5: test A,a → yes7/no6
6: terminal “accept”
7: terminal “review”.
Deduplicate byte-identical program structures before freezing. Keep the first generating parameter record and save all generating aliases. The cohort size is established by input generation, before any analysis outcomes. No seeds, random sampling or tuning. Every frozen program and every one of its 32 inputs is included.

## Baseline, extension and strong control
1. Path-insensitive baseline: start with every input at node0, visit every graph successor of a reachable conditional, and mark all32 inputs feasible at every visited node. No predicate filtering.
2. Interval control: propagate [minimum,maximum] feasible input bounds. For a conditional, enumerate integers within the current interval, partition by the predicate, and send each nonempty outgoing subset's hull to its successor. At joins take the hull of incoming intervals. Empty is distinct from a singleton. Process nodes in topological order. This intentionally loses holes and correlations; it is an authored abstract interpreter, not a claim about Ghidra.
3. Bitset extension: carry the exact 32-bit input set at each node, intersect with the predicate truth bitset for the yes successor and its complement for no. Union incoming sets at joins. Topological processing; precompute truth masks once per unique (mask,value) per program. This is restricted to immutable input and this finite domain.
4. Concrete strong control/oracle: independently execute each of the32 inputs from node0 to a terminal, retaining its full path. The union of observed (input,node) pairs is finite ground truth. It is affordable here and must be shown alongside the abstraction methods; there is no claim that bitsets are necessary for these tiny programs.

## Endpoints and work accounting
Primary endpoint: interval minus bitset false-positive (input,node) pairs, per program and exact aggregate. Also report number of programs reduced/tied/worsened and all false negatives. There are 32×8 possible pairs per program; reachable true pairs form a separate denominator. A false positive means an analysis admits an input at a node not visited by concrete execution for that input. Never label it a real vulnerability or a malware detection error.

Secondary: false-positive reachable-node counts, maximum per-node set size, stored interval endpoint count versus input-bit population and fixed32-bit storage (different units explicitly labeled), and processing work. Report concrete predicate evaluations, interval predicate evaluations, truth-mask construction evaluations and bitset operations separately. Count at most two intersections and two unions per reached conditional for bitsets; actual nonempty transfers are separately recorded. Baseline successor visits are distinct from predicate evaluations. Do not combine these unequal primitive operations into an invented speedup, matched-compute claim or runtime comparison. Wall-clock execution time is engineering metadata only.

A positive result means the finite set retains precision lost by a hull in this language. A tie is retained. Any bitset false positive/negative is an implementation failure requiring preservation and investigation. Even zero finite errors is not a real-ISA correctness claim, a new program-analysis theorem or evidence of improved student learning. The extension is an established finite-domain technique used for an independently authored teaching example, with no novelty claim.

## Budget, stopping and validation
Run every frozen program, every analysis, and all32 concrete inputs, with no early stopping. No held-out sample or inferential confidence interval: this is an exhaustive declared finite cohort. Seal inputs and protocol before writing/scoring the implementations. Preserve original results, timings, command logs, failures and deviations. No outcome-dependent cohort removal or parameter changes.

Use an independently written checker that follows each concrete path, compares every method's relation and recomputes summaries. Validate interval results using explicit set construction followed by hull membership, and bitsets using ordinary sets rather than bit operations. Include analytic fixtures, invalid input rejection and eight planted corruptions. Rerun in a clean directory and compare every scientific byte. A fresh Linux run is separate from the local rerun. Shared runtime and semantic assumptions are explicitly disclosed.

## Application
Open a saved program, select an analysis, node and actual input, inspect the graph and admitted input sets, compare a false reachability witness with the concrete path, and export the complete saved case plus a relation audit. Mark saved replay and any browser calculations distinctly. No uploaded executable or live model inference. Source links and limitations accompany exports. Do not imply endorsement, enrollment, an advising opening, or completion of a course assignment.
