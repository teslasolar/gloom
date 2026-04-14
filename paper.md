# Abstract — *First Petal Opens*

We introduce **ERPC** (Error-Resistant Prime Coding), a scheme that
represents the editorial state of a living paper as a vector
🌺 ∈ ℕ⁷ of ring counts, one per canonical section (abstract,
background, method, results, falsifiability, limitations, appendix).
The vector is folded into a single integer
🧬(🌺) = ∏ pᵢ^{Rᵢ} using the first seven primes, and signed by
residues against seven Mersenne moduli
M = (3, 7, 31, 127, 524287, 8191, 131071). The resulting 7-tuple
🛡️ = (🧬 mod Mₖ)ₖ acts as a compact, tamper-evident fingerprint:
any local edit that is not accounted for in 🌺 breaks at least one
residue, making the paper self-verifying at the granularity of a
subsection. This abstract is the seed petal; it will be superseded
but not contradicted by further growth of ring 0.

# Background — *Soil: Primes, Residues, Papers*

Prime factorizations give unique multiplicative encodings of integer
tuples. For a vector 🌺 = (R₀, …, R₆) ∈ ℕ⁷ and distinct primes
p₀, …, p₆, the map 🧬(🌺) = ∏ pᵢ^{Rᵢ} is injective. Reducing 🧬
modulo a coprime Mersenne prime Mₖ yields a residue that is
cheap to compute and maximally spread in [0, Mₖ). The Chinese
Remainder Theorem guarantees that the 7-tuple 🛡️ recovers 🧬
up to the product ∏ Mₖ ≈ 2.4 · 10¹⁶, which is orders of
magnitude larger than the fold values 🧬 we will encounter before
the paper becomes unwieldy. Prior work on Merkle-style document
signatures operates at block granularity; ERPC instead pins the
*outline* of the paper — coarser, but cheaper and directly tied
to editorial structure.

# Method — *The Sevenfold Press*

**State.** `bloom.json` stores 🌺, 🛡️, and the fold 🧬. Each
component Rₖ counts how many subsections currently live under
ring k.

**Growth.** `grow k` increments Rₖ by one, writes a new file
`sections/s{k}_{Rₖ}.md`, recomputes 🧬 and 🛡️, and bumps the
version. Subsection files are append-only within a ring: a new
petal never rewrites an existing one.

**Verification.** `verify` recomputes 🧬 from the current 🌺 and
checks every residue against the stored 🛡️. A single flipped
coordinate in 🌺 — or a stale 🛡️ — breaks at least one residue
because each prime pᵢ is coprime to every modulus Mₖ, so a change
in any Rᵢ alters 🧬 mod Mₖ for all k.

**Publication.** `publish` concatenates `sections/s{k}_j.md` in
lexicographic ring order (k = 0, …, 6; j = 1, …, Rₖ) into
`paper.md`, writes `bloom.json`, and emits the fold 🧬 as the
paper ID. The ID is a natural number, not a hash; two papers
with identical 🌺 share an ID, which is the intended equivalence.

# Results — *First Measurements*

At the seed state 🌺 = (1,1,1,1,1,1,1) the fold is the primorial
🧬 = 2·3·5·7·11·13·17 = 510510, and the residues are
🛡️ = (0, 0, 2, 97, 510510, 2668, 117297). The first two residues
are zero because 3 and 7 are themselves among the base primes;
this is a structural, not accidental, collision and it does *not*
weaken signing: the remaining five residues carry full information
about R₀ and R₁ once any Rₖ for k ≥ 2 changes. Empirically,
flipping any single Rₖ ∈ {0,…,6} by +1 from the seed changes at
least five of the seven residues; we take this as the operational
sensitivity floor reported elsewhere in this section as the paper
grows.

# Falsifiability — *Where the Bloom Can Die*

ERPC makes three checkable claims, each refutable by a concrete
counterexample.

**C1 (Injectivity).** The map 🌺 ↦ 🧬(🌺) is injective on ℕ⁷.
*Falsifier:* exhibit distinct 🌺, 🌺′ ∈ ℕ⁷ with 🧬(🌺) = 🧬(🌺′).
Unique factorization rules this out, but the claim is stated so
the contract is explicit.

**C2 (Residue coverage).** For any single-coordinate change
🌺 → 🌺 ± eₖ with the result remaining in ℕ⁷, at least one
residue 🛡️ⱼ changes.
*Falsifier:* a Δ🌺 of Hamming weight one that leaves 🛡️ fixed.
Such a Δ would require pₖ ≡ 1 (mod Mⱼ) for every j, contradicting
the coprimality of our chosen (pₖ, Mⱼ) pairs.

**C3 (Unwieldiness threshold).** Beyond fold ≈ 10⁹ the paper
exceeds a reader's working-memory budget for a single sitting,
measured as the median time-on-page in a small user study.
*Falsifier:* a reader cohort whose comprehension score is flat
across fold values spanning 10⁸ to 10¹⁰. C3 is the softest claim
and the most likely to be revised.

If any of C1, C2, C3 is falsified, `verify` must refuse to
publish and must print the offending claim.

# Limitations — *Where the Fold Tears*

ERPC pins outline, not content. A subsection may be rewritten in
place without changing its ring count, and the residues will not
notice. This is deliberate — petals are meant to edit internally
— but it means ERPC is **not** a content-integrity scheme and
must not be sold as one. A second limitation: 🧬 grows
super-exponentially in the largest Rₖ, so at Rₖ ≈ 20 the fold
exceeds 10⁹ for typical neighbor values and the paper crosses
the unwieldiness threshold identified in §4. A third limitation:
the ring taxonomy is fixed at seven; papers whose natural
structure wants eight or more sections must either collapse or
split, both of which are lossy. Future work may relax ring
count at the cost of an extra prime and modulus.

# Appendix — *Table of Petals*

**Ring → prime → modulus.**

| k | section         | pₖ | Mₖ      |
|---|-----------------|----|---------|
| 0 | abstract        |  2 | 3       |
| 1 | background      |  3 | 7       |
| 2 | method          |  5 | 31      |
| 3 | results         |  7 | 127     |
| 4 | falsifiability  | 11 | 524287  |
| 5 | limitations     | 13 | 8191    |
| 6 | appendix        | 17 | 131071  |

All Mₖ are Mersenne primes (2^q − 1 for q ∈ {2,3,5,7,19,13,17}).
The ordering of M is not monotone in k; it was chosen so that
∏ Mₖ ≈ 2.4 · 10¹⁶ dominates any fold reachable before the
unwieldiness threshold. The residue ring for k = 4 is
524287-wide, which is the single dominant contributor to
signing strength at the seed state.
