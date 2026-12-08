# Interface checks and limits

Actual Chrome checks covered 1200×900 desktop and 390×844 phone opening views, all four analysis methods, node and input selection, all filter categories, empty search and reset, invalid input32 and recovery, previous/next cases, saved trace stepping, finite playback and Pause, node instructions, per-input audit, separate work metrics, source/evidence disclosures and exports. The phone's initial 475px overflow came from intrinsic form sizing; minmax(0,1fr) columns and min-width:0 corrected it. Final document width was 390px. The graph has a separate vertical phone composition, with all eight nodes inspected. Branch-label overlap was fixed and rechecked on both layouts.

Case 1's actual native JSON download matched every original saved byte. Its interval CSV had 256 rows and 10 fields per row, all compared with the selected saved program, analysis relation and concrete paths. No browser download was inferred merely from a click.

A private QA server generated first-request HTTP 503 errors for cases 1, 2 and 3, an invalid record structure and a failed index request. All errors appeared in the interface and explicit retries restored the expected saved cases. The server and injected audit controls are excluded from publication. Loading states were observed, rather than labeled live execution.

Keyboard Tab moved from N1 to N2, Enter selected N2, and a focused trace Back control retained focus after redraw with a visible 3px outline. Full keyboard traversal remains unrun. Opt-in playback reached the final 4/4 trace state and returned to Play; Pause also worked. Reduced-motion CSS is present, but an OS setting/emulation was not tested. Verified 200% browser zoom and spoken screen-reader testing remain unrun.

First desktop and final inspected desktop/phone axe states showed zero violations, with 28 incomplete contrast checks on SVG text. Color ratios for actual text/palette pairs are recorded separately; these calculations do not convert the incomplete checks into a full manual accessibility audit. Screenshots and source inspection supported the hierarchy and graph-label fixes. The first reports and failures were retained privately.

UI critique: the first case demonstrates the finding with input 1 at node 1; method comparison changes the actual admitted set and trace rather than prose alone. True/false memberships have text labels as well as colors. Every graph instruction has a table alternative and native node buttons. The phone grid retains 32 selectable inputs without document overflow. Sources, denominators, established-method context and finite-language limits sit beside the finding and in disclosures.

Performance service responses, fresh Linux output checks and hosted deployment proofs are separate evidence. A quota error is unavailable, not a perfect score. Until separately observed and recorded, no fresh environment or hosted verification claim is made from this local report.
