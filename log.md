# Research and review · 26 December 2026

## Scope and evidence

We read the [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt) and checked [the problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8772) against the Founding Collection and contributions index. The question uses expert review. Searches for both forms of the identifier and for thin cylinders did not locate an earlier submission on it. We compared the problem with PC-8765 on exact axial constants and PC-8774 on bigeodesics. The cylinder problem offered a concrete way to use the recent unrestricted estimates and test a predicted change of fluctuation law.

[Chatterjee and Dey](https://arxiv.org/pdf/0911.5702), especially §8, identify the importance of wandering and discuss conditional results, including the role of monotonicity of the crossing variance. See also [Auffinger, Damron and Hanson, Question 20](https://arxiv.org/pdf/1511.03262#page=72) and [Damron, Hanson, Houdré and Xu, Theorem 2](https://arxiv.org/pdf/1810.08270#page=4) on fluctuation lower bounds. Our result addresses the planar finite-exponential-moment setting in the question. We found no matching resolution in the literature searched. This was a targeted check.

## Exact external inputs

The three inputs in the [statement](README.md) are from [*Fluctuations and curvature in planar first-passage percolation*, Theorem A](https://hexagonmath.org/pdf/2612.02098v1#page=1) and the [FPP-fluctuations project at the revision inspected](https://github.com/scottnarmstrong/FPP-fluctuations/tree/963cdb40fa18cdf38e3c0b30d5dfa6d30d15770d). The paper credits Astra 6.3, prompted by Scott Armstrong. The project labels the papers as AI-produced proposed proofs without human refereeing and reports separate Lean checking of formal statements. We inspected the [manifest](https://github.com/scottnarmstrong/FPP-fluctuations/blob/963cdb40fa18cdf38e3c0b30d5dfa6d30d15770d/lean/frozen-anchors.json) and the following three theorem statements.

* [A-P1, size of both errors](https://github.com/scottnarmstrong/FPP-fluctuations/blob/963cdb40fa18cdf38e3c0b30d5dfa6d30d15770d/lean/FPPFluctuations/Frozen/Curvature/EvarianceAndMeanPassageTimeOneThirdOfUseful.lean).
* [A-P2, absolute point error](https://github.com/scottnarmstrong/FPP-fluctuations/blob/963cdb40fa18cdf38e3c0b30d5dfa6d30d15770d/lean/FPPFluctuations/Frozen/Curvature/MeasureAbsPassageTimeSubGtLeOfUseful.lean).
* [A-P3, two derivatives and the curvature bounds](https://github.com/scottnarmstrong/FPP-fluctuations/blob/963cdb40fa18cdf38e3c0b30d5dfa6d30d15770d/lean/FPPFluctuations/Frozen/Curvature/ContDiffTwoSlopeCostOfUseful.lean).

We use these results as cited mathematical inputs. We did not rebuild or independently audit the external Lean project. The present cylinder proof is not formalized. The implication from the three stated estimates to the cylinder conclusions can be read separately.

## Development

A direct repair along the end columns would cost order $h$, larger than the expected error at a single slab. The dyadic row construction aims for a repair on the smaller fluctuation scale. A union bound over all possible exits on a side would also lose a scale-dependent factor. The two exterior targets reduce this to a uniform upper estimate that can be chained.

The next difficulty was to make a whole slab slow irrespective of the incoming path. A single slow point pair need not suffice. Using short padding for each small pair of end intervals makes the subtraction error small at a fixed positive probability cost. Positive association then takes care of all pairs, and concatenation amplifies the delay. We considered using the directed landscape to produce support estimates. The lower mean error and the concatenation contradiction in the opposite direction allow us to dispense with it.

## Audit

We checked the admissible laws and each cited input separately, in particular the **lower** bound on the nonrandom error. We checked the two exterior targets for each side, the ranges of the quadratic estimates, subdivision failures including the last trial, extreme endpoint rows and rounding. We checked positive association for both types of events, the removal of first-to-last visits in the infinite cylinder, edge ownership at slab boundaries, and the difference between independent projections and martingale resampling. We reviewed the block lengths, the centring and variance comparison, and the order of the two limits in the Gaussian contradiction. A separate Codex agent also checked both proof files.

The [diagnostic](verify.py) uses a fixed random seed and integer shortest paths on finite grids. It tries both zero and strictly positive edge laws. The outer two columns on either side allow excursions in the finite tests. It checks endpoint repairs, the ordered crossing lower bound and both directions of (9) for free and fixed endpoints. It tests replacements both with and without the boundary edges. It does not establish probability asymptotics. The full run returned

~~~text
Endpoint repairs: 270
Strict gains with exterior or end-column edges: 171
Resamplings checked for both observables: 2160
~~~

After clarifying the width convention and grid notation we reviewed the entire inference again, from the input estimates to both cases of the cutoff. We repeated the checks, inspected the statement against the proof and checked file links, credit and licensing. No unresolved issue was found in the internal review. The higher-dimensional and general moment questions remain open here.
