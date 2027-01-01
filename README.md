# Erdős #283 (p(x)=x² case): an upper bound a(9) ≤ 87178 for OEIS A297896

**Author:** David Balsa <davidbp87@gmail.com>
**Consent to publish with author's name:** yes.
**Produced by:** Muse Spark 1.3 (AI). David Balsa authorised the work but
did not personally check the mathematics. No human peer review.

## Statement

Erdős problem #283 asks, for a polynomial p with positive leading coefficient
and no fixed common divisor ≥ 2, whether every sufficiently large m can be
written as m = Σ p(nᵢ) with distinct nᵢ whose reciprocals sum to 1. The
problem is proved in general (see erdosproblems.com/283); this note is a
finite partial result about the classical case p(x) = x², in the direction of
Alekseyev's exact thresholds.

Call m **t-representable** if there are distinct integers
t ≤ x₁ < … < xₖ with Σ 1/xᵢ = 1 and Σ xᵢ² = m. OEIS A297896 lists
a(t) = the largest integer that is not t-representable, for t = 1..8:

    8542, 8542, 8623, 9623, 12367, 15707, 19116, 24317

(a(1) = 8542 is Alekseyev 2019, arXiv:1801.05928; a(6) = 15707 likewise.)
The next term a(9) is not listed. We prove:

**Theorem.** Every integer m > 87178 is 9-representable. Hence
24317 ≤ a(9) ≤ 87178 (the lower bound because 24317 is not 8-representable,
so it is not 9-representable either).

This is a finite partial result only: it does not determine a(9), does not
solve #283 (already proved by others), and is not prize-eligible.

## Proof

### 1. Four 9-translations of scale 4

For each residue class mod 4 we give a set Y with min Y ≥ 9, Σ_{y∈Y} 1/y = 1/2,
and every y < 18 or odd:

| Y | shift s = Σ y² | s mod 4 |
|---|---|---|
| 9, 10, 11, 15, 21, 33, 45, 55, 77 | 13036 | 0 |
| 9, 11, 14, 15, 21, 33, 35, 45, 55, 77 | 14357 | 1 |
| 10, 11, 13, 15, 21, 33, 39, 45, 55, 77, 117 | 28334 | 2 |
| 11, 13, 14, 15, 21, 33, 35, 39, 45, 55, 77, 117 | 29655 | 3 |

(These are 9-translations in Alekseyev's terminology, with k = 2; the first
is also one of his 6-translations.) If m is 9-representable by a set X, then
4m + s is 9-representable by Y ∪ {2x : x ∈ X}: the reciprocal sums are
1/2 + 1/2 = 1, the squares sum to s + 4m, all elements are ≥ 9, and the two
parts are disjoint because an element of {2x : x ∈ X} is even and ≥ 18, while
every y ∈ Y is < 18 or odd.

### 2. Base interval by exact DP

Let N = 27720. A subset X of {x ≥ 9 : x | N} with Σ N/x = N satisfies
Σ 1/x = 1, so Σ x² is 9-representable. An exact subset-sum DP over the
reciprocal numerator r = Σ N/x (0 ≤ r ≤ N), with bitsets of attainable sums
of squares, over the 60 variables {x ≥ 9 : x | 27720, x² ≤ 378367}, shows:

**Computation.** Every m with 87179 ≤ m ≤ 378367 is attained
(gaps_from_87179 = 0; the largest unattained value ≤ 378367 is 87178 —
unattained only by this divisor-restricted family, which does **not** prove
87178 is not 9-representable in general).

Note 378367 = 4·87178 + 29655 = 4L + s_max with L = 87178.

### 3. Induction

We show every m > L is 9-representable by strong induction on m. For
L < m ≤ 4L + s_max this is the computation. For m > 4L + s_max, choose the
translation whose shift s ≡ m (mod 4); then m' = (m − s)/4 is an integer with
L < m' < m (since m > 4L + s_max ≥ 4L + s), so m' is 9-representable by the
induction hypothesis, and m = 4m' + s is 9-representable by §1. ∎

## Verification

`./run_tests.sh` (a few minutes):

- `dp_coverage.cpp` — the DP of §2 in C++ (bitsets indexed by reciprocal
  numerator). Output:
  `B=378367 vars=60 gaps_from_87179=0 last_gap=87178 fnv1a=c13fb05187ade5d1`
  (FNV-1a 64-bit hash of the coverage bitset, bit m = byte m/8, bit m mod 8).
- `verify.py` — independent Python (stdlib only) verification:
  exact `Fraction` checks of the four translations and their shifts/residues;
  a brute-force control (DP vs subset enumeration on a 21-variable set,
  including the known representation of 26473); negative controls (a tampered translation
  is rejected; removing x = 9 changes small-range coverage); and a full
  independent DP with Python integer bitmasks reproducing gaps = 0,
  last_gap = 87178 and the same FNV-1a hash c13fb05187ade5d1.

The DP transition iterates the reciprocal numerator downward, so each
variable x is used at most once; all arithmetic is exact integer arithmetic.

## Novelty and limits

See NOVELTY.md. In short: OEIS A297896 (checked 2027-01-01) lists a(t) only
for t ≤ 8 with keyword `more`, and searches of EPAD submissions, Zenodo and
DataCite on 2027-01-01 located no a(9) value or upper bound and no
9-representability threshold. A negative search is not a proof of priority.
The exact value of a(9) remains open here; closing it would need exact
non-representability certificates in (24317, 87178], which the methods tried
(backtracking with Alekseyev's Lemma 2 bounds, MILP, annealing) did not reach.

## References

- M. A. Alekseyev, *On partitions into squares of distinct integers whose
  reciprocals sum to 1*, arXiv:1801.05928 (2018); in *The Mathematics of
  Various Entertaining Subjects*, vol. 3, Princeton UP, 2019, pp. 213–221.
  (t-representability, t-translations, Theorem 6 criterion.)
- OEIS A297896, A297895, A303400.
- Erdős problem #283, erdosproblems.com/283 (proved in general; GPT 5.5 Pro
  prompted by Price, per that page).
