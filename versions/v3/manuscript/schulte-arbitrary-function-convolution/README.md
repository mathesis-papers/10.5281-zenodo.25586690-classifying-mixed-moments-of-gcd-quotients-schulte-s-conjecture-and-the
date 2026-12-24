# Classifying mixed moments of gcd quotients: Schulte's conjecture and the identity of Haukkanen and Wang

The note proves, for every positive integer `n` and every complex function `f`
on the positive integers,

`A_f(n) = sum_{d|n} f(d) phi(d) H(n/d)`, where `H(m) = sum_{e|m} e phi(e)`.

The quotient distribution is `phi(d) H(n/d)` for each positive divisor `d`
of `n`. Multiplicativity, the row-sum specialization, triangle reflection
and endpoint formulas, the recorded prime-power and Dirichlet-series
identities, and Manyama's quadratic double-sum identity in A350156 are
treated in the note. Theorem 1 classifies mixed moments by shifted
exponents. The proof in Section 2 also derives the convolution from
Haukkanen and Wang (1996), equation (3.2). Proposition 4 proves Eldar's
two-term asymptotic with remainder O(x^(5/2)). Section 4 relates powers of total quotients to equation (3.3) of Haukkanen and Wang.
The checker includes chains of lengths 1 through 4 for n=1,...,16,
testing all exponent vectors with entries from 0 through 4.

## Files and reproduction

- `note.tex`: complete source, including its bibliography.
- `note.pdf`: readable mathematical note, supplied separately.
- `metadata.json`: authors, license, problem identifiers and evidence link.
- `verify.py`: standard-library Python 3.8+ exact finite checker.
- `verification.json`: expected checker output for moduli 1 through 160.

Build with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, use a current LaTeX distribution:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

The bibliography is embedded, so no separate BibTeX run is necessary.
Run the finite checker and compare its output:

```sh
python3 verify.py --limit 160 --output verification-recomputed.json
cmp verification.json verification-recomputed.json
```

## Mathematical coverage

The exact posing statement is the arbitrary-function conjecture in COMMENTS
of [OEIS A350900, revision 13](https://oeis.org/history/view?seq=A350900&v=13).
The note gives a complete written proof and distinguishes the classical
counting method from the earlier row formulas recorded by Manyama and Eldar
in [A373059](https://oeis.org/A373059).

The pinned [arbitrary-weight Lean declaration](https://github.com/the-omega-institute/trureturing/blob/ee91729ca3001820436ed688351d62f7e219db99/D5/S3/ArithSums/SchulteArbitraryGcdQuotientConvolution.lean)
states the complex-weight convolution, normalized multiplicativity,
independence from the zero extension, and specialization to row sums.
The pinned [row-sum Lean declaration](https://github.com/the-omega-institute/trureturing/blob/ee91729ca3001820436ed688351d62f7e219db99/D5/S3/ArithSums/SchulteGcdQuotientRowSumConvolution.lean)
states the natural-number row convolution. The joint distribution and classification,
triangle identities, and prime-power and series calculations have written
proofs in the note. The checker establishes finite identities over its explicit
ranges; it is not a proof of an unrestricted universal assertion.

## Authors and license

Haobo Ma — ChronoAI Pte Ltd, Singapore.

Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore.

This note and its accompanying original source and checker are licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
(`cc-by-4.0`). Cited sources retain their respective rights.
