# Classifying mixed moments of gcd quotients: Schulte's conjecture and the identity of Haukkanen and Wang

**Authors:** Haobo Ma, Wenlin Zhang

We give a counting proof of Werner Schulte's two conjectures on gcd quotients (OEIS A350900, revision 2, 21 January 2022, COMMENTS and FORMULA), both consequences of Haukkanen and Wang's identity (1996, p. 335, equation (3.2)). The count gives the joint distribution of successive gcd quotients. Two mixed moments agree for every modulus exactly when their exponents, shifted by the numbers of remaining steps, form the same multiset. This criterion explains a family of identities recorded by Manyama. We prove the converse to Schulte's multiplicativity assertion and prove Eldar's two-term asymptotic (A373059) with remainder O(x^(5/2)).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25586691](https://doi.org/10.5281/zenodo.25586691)
- Concept DOI: [https://doi.org/10.5281/zenodo.25586690](https://doi.org/10.5281/zenodo.25586690)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [schulte-arbitrary-function-convolution](https://mathesis-omega-research.apps.chrono-ai.fun/papers/schulte-arbitrary-function-convolution?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Classifying mixed moments of gcd quotients: Schulte's conjecture and the identity of Haukkanen and Wang. Mathesis, version 3. https://doi.org/10.5281/zenodo.25586691

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee91729ca3001820436ed688351d62f7e219db99/D5/S3/ArithSums/SchulteArbitraryGcdQuotientConvolution.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee91729ca3001820436ed688351d62f7e219db99/D5/S3/ArithSums/SchulteArbitraryGcdQuotientConvolution.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee91729ca3001820436ed688351d62f7e219db99/D5/S3/ArithSums/SchulteArbitraryGcdQuotientConvolution.lean) | No public receipt |
| Proposition (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee91729ca3001820436ed688351d62f7e219db99/D5/S3/ArithSums/SchulteArbitraryGcdQuotientConvolution.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee91729ca3001820436ed688351d62f7e219db99/D5/S3/ArithSums/SchulteArbitraryGcdQuotientConvolution.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
