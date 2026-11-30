# Proof companion

The complete analytic proof is in the [frozen note](C02_research_note_v0.2.pdf) and editable LaTeX inside the ZIP. This companion maps its argument; it does not replace the full proof.

1. Two equally weighted 2×3 modules have identical rectangular count distributions and pair laws but crossing counts 2/6 and 0/6. The parity extension uses l=max(1,k−2) fair bits, yields width 4+l and crossing probabilities 1/(3·2^l) and zero, preserving the required matching.
2. Decorate corridors between wet rooms with M disjoint two-row strips; the crossing probability is 1−(1−a)^M versus zero. A locally thinned iid seed process places length-2R crosses; separation of center/tip coordinates prevents unintended contacts. The field is translation equivariant and reads marks within radius 10R, not a globally shifted tiling.
3. Conditional on seed geometry, disjoint modules are sampled independently. Each rectangle intersects modules in rectangles; matching counts convolve with deterministic offsets. Low-order joint laws factor in the same way. Common independent site flips preserve matching and give uniform finite energy.
4. Good coarse tiles (analysis grid only) have a retained cross whose corridors succeed and are unflipped. Neighboring good crosses meet. Their indicators have fixed 128-dependence. Choose c,K,M,R,epsilon sequentially using the five-term failure bound in the note. A finite-dependence contour estimate gives positive probability of infinite connectivity; ergodicity gives almost sure percolation.
5. The other pre-noise field has no crossing corridor; each wet component meets at most one room, with diameter ≤5R. Any infinite post-noise wet path must use infinitely many distinct originally dry flipped sites, with consecutive such sites at sup distance ≤5R+2. A bounded-degree path union bound for sufficiently small epsilon rules this out.

The analytic steps establish the infinite result, whereas the exact finite verifier checks the modules and deterministic geometry. The result is self-posed and internally audited; no external referee or full formal proof has been claimed.
