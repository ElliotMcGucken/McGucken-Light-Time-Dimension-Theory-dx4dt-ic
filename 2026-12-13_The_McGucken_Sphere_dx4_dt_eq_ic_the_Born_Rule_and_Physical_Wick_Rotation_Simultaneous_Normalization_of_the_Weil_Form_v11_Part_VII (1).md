# Part VII. The McGucken Sphere dx₄/dt = ic, the x₄ tick chain and monotonicity between the Born amplitude and the Born probability

## 59. The complete Weil form as the exponent derivative of the completed zeta function of the x₄ tick chain

The McGucken Principle states that the fourth dimension x₄ is expanding at the velocity of light: dx₄/dt = ic as a spherically symmetric McGucken Sphere whose wavelength sets the action h and whose volume defines relativity's null sphere and quantum mechanics' nonlocality.

*McGucken Principle anchor.* Everything in this part descends from the physical expansion of the McGucken Sphere dx₄/dt = ic. Three results are used, each a theorem of dx₄/dt = ic and each quoted in §59.1. The first is the diameter readout of the McGucken Sphere of §35 and Theorem 24 of this paper, which gives the Born probability Pₙ = n⁻¹ and the Born amplitude Cₙ = n^(−1/2) for two cuts of the McGucken Sphere in radius ratio n. The second is the photon entropy on the McGucken Sphere, Theorem 10 of [39]. The third is the Gaussian spreading on the x₄ tick chain, Theorem 437 of [40], whose Mellin transform is Riemann's completed zeta function ξ(s). From these three theorems this part proves two results. Theorem 71: the complete Weil form 𝒲(f) of equation (4.2), written with the exponent σ in place of the exponent 1/2 of the Born amplitude, equals the derivative of log|ξ(σ+iω)| with respect to σ integrated against the spectrum |f̂(ω)|² of the McGucken Sphere history, and 𝒲(f) is its limit as σ ↓ 1/2. Theorem 72: the all-length theorem of §11 is equivalent to the increase of |ξ(σ+iω)| in σ for σ > 1/2. The increase is proved for σ ≥ 1, the exponent of the Born probability Pₙ = n⁻¹. The interval 1/2 < σ < 1, between the exponent of the Born amplitude and the exponent of the Born probability of the McGucken Sphere, is the part that remains to be derived.

### 59.1 The three theorems of dx₄/dt = ic used, quoted

*The diameter readout of the McGucken Sphere (this paper, §35 and §37).* Section 35 projects the round cut of the McGucken Sphere of radius R on a diameter and obtains, for a second cut of radius R′ = nR, n ≥ 1, "the probability of the old aperture, the aligned overlap and the information in the specified outcome":

Pₙ = ∫ from −R to R of |u_(nR)|² dz = n⁻¹,  Cₙ = ⟨u_R, u_(nR)⟩ = n^(−1/2),  Iₙ = −log Pₙ = log n.

Section 37 writes, for s = σ + iω, n^(−s) = e^(−σIₙ) · e^(−iωIₙ) with |n^(−s)|² = e^(−2σIₙ), and states: "For even one n > 1, equality with Pₙ fixes σ = 1/2." In the dx₄/dt = ic Geometric Channel, σ is the exponent of the modulus e^(−σIₙ) retained between two cuts of the expanding McGucken Sphere. In the dx₄/dt = ic Algebraic Channel, ω is the frequency of the unitary character e^(−iωIₙ) of the dilation group of §35. The modulus depends on σ alone and the phase on ω alone, so neither reading passes through the other.

*The photon entropy on the McGucken Sphere.* Theorem 10 of [39] reads: "For an ensemble of photons emitted at spacetime event p₀ and propagating on the McGucken Sphere of radius R(t) = c(t−t₀), the Shannon entropy is

S(t) = k_B ln(4π(c(t−t₀))²)

with strict positive rate

dS/dt = 2k_B/(t−t₀) > 0 for all t > t₀.

The sphere grows because x₄ advances at rate c; the entropy grows because the sphere grows." Between the cuts of radius R and nR the increment of this entropy is ΔS(n) = 2k_B log n, which is the relation (2.4) of §2. Therefore

**n^(−s) = exp(−σ · ΔS(n)/(2k_B)) · exp(−iω · ΔS(n)/(2k_B)),  s = σ + iω.**  (59.1)

The Born amplitude Cₙ is the value σ = 1/2, which is equation (32.11). The Born probability Pₙ is the value σ = 1.

*The x₄ tick chain.* Theorem 437 of [40] reads: "Let K_τ(x) = (4πDτ)^(−1/2) e^(−x²/4Dτ) be the Gaussian spreading of the McWick-rotated form of dx₄/dt = ic (Theorem 58), and let the McGucken Sphere ticks along x₄ sit at x = na, n ∈ ℤ, with a the tick spacing (a = ℓ_P at the horizon tier). Set t = a²/(4πDτ). Then:

1. The tick-chain sum of the spreading weight is Jacobi's theta function, ∑_(n∈ℤ) e^(−n²a²/4Dτ) = ∑_(n∈ℤ) e^(−πn²t) = θ(t), and Poisson summation on the chain gives θ(1/t) = √t θ(t).

2. The Mellin transform of the chain sum is Riemann's completed zeta: for Re(s) > 1, ∫₀^∞ ((θ(t)−1)/2) t^(s/2−1) dt = π^(−s/2) Γ(s/2) ζ(s), and (i) gives the functional equation ξ(s) = ξ(1−s) for ξ(s) = ½ s(s−1) π^(−s/2) Γ(s/2) ζ(s). The involution t ↦ 1/t of the chain is the involution s ↦ 1−s of the spectrum, whose fixed line is Re(s) = 1/2."

Its third item treats the same Gaussian spreading on a lattice of dimension n. The theorem concludes: "The 1/2 of the critical line is therefore the half-dimension n/2 of a one-dimensional tick chain carrying Gaussian spreading, and under dx₄/dt = ic the one dimension that carries the McGucken Sphere's ticks is x₄. The theorem locates the critical line; it does not place the zeros on it (the Riemann Hypothesis)." Theorem 426 of [40] places the primes in the same channel: "The Riemann zeta function in its Euler product form ζ(s) = ∏_p (1 − p^(−s))⁻¹ and the von Mangoldt prime sum ∑_p log p · χ_p both reside in the i-free spectrum (the Geometric Channel / Wick-rotated structure) of dx₄/dt = ic, not in the i-explicit unitary evolution (the Algebraic Channel)."

The function ξ(s) used below is the one in item 2 of Theorem 437. The half-dimension 1/2 of Theorem 437 and the exponent 1/2 of the diameter overlap Cₙ of §35 are two derivations of the same number from dx₄/dt = ic: the first from the one dimension x₄ that carries the McGucken Sphere's ticks, the second from the one-dimensional diameter measure of the McGucken Sphere's round cut. The inputs of the first are the Gaussian spreading and Poisson summation on the chain. The inputs of the second are the uniform surface measure and the aligned overlap. Neither derivation uses the other.

### 59.2 The Weil form at exponent σ

Let f ∈ C_c^∞(0,L), let g(a) = ⟨f, U_a f⟩ and c₀ = log(4π) + γ_E as in §4, and let σ ≥ 1/2. Define

𝒲_σ(f) = 4 ∫₀^∞ cosh(a/2) e^(−(σ−1/2)a) Re g(a) da
  − c₀ g(0) + ∫₀^∞ [g(0) − e^(a/2) e^(−(σ−1/2)a) Re g(a)] / sinh a da
  − 2 ∑_(2 ≤ n < e^L) Λ(n) n^(−σ) Re g(log n).  (59.2)

This is equation (4.2) with g(a) replaced by g(a) e^(−(σ−1/2)|a|) for a ≠ 0. The prime weight Λ(n)/√n of (4.2), which carries the Born amplitude Cₙ = n^(−1/2) of the McGucken Sphere, becomes Λ(n) n^(−σ) = Λ(n) exp(−σ ΔS(n)/2k_B) by (59.1). At σ = 1/2, 𝒲_(1/2)(f) = 𝒲(f). At σ = 1 the prime weight is Λ(n) Pₙ, the von Mangoldt weight times the Born probability of the McGucken Sphere's diameter readout.

**Theorem 71 (the Weil form at exponent σ is the σ-derivative of log|ξ|; built on Theorem 24 of this paper, Theorem 10 of [39] and Theorem 437 of [40], each a theorem of dx₄/dt = ic).** Let f ∈ C_c^∞(0,L) and let Θ = sup{Re ρ : ξ(ρ) = 0}, so that 1/2 ≤ Θ ≤ 1. Then:

1. The function σ ↦ 𝒲_σ(f) of (59.2) extends to an entire function of σ, and 𝒲_σ(f) → 𝒲(f) as σ ↓ 1/2.

2. For every σ > Θ,

**𝒲_σ(f) = (1/π) ∫_ℝ |f̂(ω)|² · ∂/∂σ log|ξ(σ+iω)| dω.**  (59.3)

Identity (59.3) holds for every σ > 1 with no hypothesis on the zeros, and for every σ > 1/2 when Θ = 1/2.

**Proof.** Everything below descends from the physical expansion of x₄ at the velocity of light from every event, dx₄/dt = ic, with the McGucken Sphere's wavelength setting the action h: the history f is a history of McGucken Sphere cuts in logarithmic radius (§2), the weights n^(−σ) are (59.1), and ξ is the Mellin transform of the x₄ tick-chain sum of Theorem 437.

*Step 1 (the case σ > 1).* The product ξ(s) = ½ s(s−1) π^(−s/2) Γ(s/2) ζ(s) of Theorem 437 gives, with ψ = Γ′/Γ,

ξ′/ξ (s) = 1/s + 1/(s−1) − (log π)/2 + ½ ψ(s/2) + ζ′/ζ (s).  (59.4)

For Re s > 1, ξ(s) ≠ 0 and ∂/∂σ log|ξ(σ+iω)| = Re (ξ′/ξ)(σ+iω). From g(a) = ∫ f̄(x) f(x−a) dx and the Fourier convention of §4,

|f̂(−ω)|² = ∫_ℝ g(a) e^(iωa) da,  g(a) = ∫_ℝ |f̂(−ω)|² e^(−iωa) dω/(2π).

Since ξ(s̄) is the complex conjugate of ξ(s), the function |ξ(σ+iω)| is even in ω, so |f̂(ω)|² may be replaced by |f̂(−ω)|² in (59.3). The three groups of terms in (59.4) are evaluated separately.

*The two poles.* For δ > 0 the Fourier transform of e^(−δ|a|) is 2δ/(δ²+ω²), hence

(1/π) ∫_ℝ |f̂(−ω)|² · δ/(δ²+ω²) dω = ∫_ℝ g(a) e^(−δ|a|) da.

With Re(1/s) = σ/(σ²+ω²) and Re(1/(s−1)) = (σ−1)/((σ−1)²+ω²), taking δ = σ and δ = σ−1 > 0 and using e^(−σa) + e^(−(σ−1)a) = 2 cosh(a/2) e^(−(σ−1/2)a) gives the first line of (59.2).

*The real place.* Gauss's integral ψ(u) − ψ(v) = ∫₀^∞ (e^(−vt) − e^(−ut)) / (1 − e^(−t)) dt for Re u, Re v > 0, with u = (σ+iω)/2, v = 1/4 and t = 2a, gives

Re ψ((σ+iω)/2) − ψ(1/4) = 2 ∫₀^∞ k_∞(a) (1 − e^(−(σ−1/2)a) cos(ωa)) da,

with k_∞ the angular kernel (7.1) of the McGucken Sphere. Since (1/π) ∫ |f̂|² dω = 2g(0), ψ(1/4) − log π = −d₀ (§7) and 2k_∞(a) = e^(a/2)/sinh a, integration against |f̂(−ω)|² dω/π gives

−d₀ g(0) + ∫₀^∞ (e^(a/2)/sinh a) (g(0) − e^(−(σ−1/2)a) Re g(a)) da.

The exchange of the two integrals is justified by Tonelli's theorem: the integrand is bounded by k_∞(a) · min(2, (σ−1/2)a + ω²a²/2) · |f̂(−ω)|², and f̂ decreases faster than every power. By ∫₀^∞ (1 − e^(a/2))/sinh a da = −π/2 − log 2 and d₀ = c₀ + π/2 + log 2 (§7), this is the second line of (59.2).

*The primes.* For σ > 1, ζ′/ζ (s) = −∑ₙ Λ(n) n^(−s) converges absolutely, so

(1/π) ∫_ℝ |f̂(−ω)|² · Re(−∑_(n≥2) Λ(n) n^(−σ−iω)) dω = −2 ∑_(n≥2) Λ(n) n^(−σ) Re g(log n),

and g(log n) = 0 for log n ≥ L. This is the third line of (59.2). Adding the three groups proves (59.3) for σ > 1.

*Step 2 (continuation to σ > Θ).* The left side of (59.3) is entire in σ: g is bounded with support in [−L, L], and the integrand of the real-place term is O(1) as a → 0. The right side is real-analytic on σ > Θ. Indeed ξ′/ξ is holomorphic on Re s > Θ, and on each closed half-plane Re s ≥ Θ + η, η > 0, it is bounded by a constant times log(2 + |Im s|) by the partial-fraction estimate of [10, §9.6], each term of which is at most 1/η. Hence G(s′) = ∫ |f̂(ω)|² (ξ′/ξ)(s′+iω) dω is holomorphic on Re s′ > Θ by Morera's theorem, and the right side of (59.3) is Re G(σ)/π. Two real-analytic functions on the interval (Θ, ∞) that agree on (1, ∞) agree on (Θ, ∞). This proves item 2.

*Step 3 (the limit).* As σ ↓ 1/2 the integrands of (59.2) converge pointwise to those of (4.2) and are dominated by integrable functions independent of σ ∈ [1/2, 1]. Dominated convergence gives 𝒲_σ(f) → 𝒲(f). This proves item 1. ∎

**Theorem 72 (monotonicity criterion; built on Theorem 71 and on Theorem 8 with §11 of this paper).** The following statements are equivalent.

1. 𝒲(f) ≥ 0 for every L > 0 and every f ∈ C_c^∞(0,L): the unit-gain measurement on the McGucken Sphere history exists at every length (Theorem 8).

2. For every real ω, |ξ(σ+iω)| is strictly increasing in σ on σ > 1/2: ∂/∂σ log|ξ(σ+iω)| > 0.

3. Every zero of ξ has real part 1/2.

With no hypothesis, ∂/∂σ log|ξ(σ+iω)| > 0 for every σ ≥ 1 and every real ω.

**Proof.** Everything below descends from the physical expansion of x₄ at the velocity of light from every event, dx₄/dt = ic, with the McGucken Sphere's wavelength setting the action h: ξ is the Mellin transform of the x₄ tick-chain sum (Theorem 437), and statement 1 is the unit-gain measurement on the McGucken Sphere history of Theorem 8.

The Hadamard product of ξ over its zeros ρ = β + iγ, taken over the pairs ρ, 1−ρ [10, §2.12], gives ξ′/ξ (s) = ∑_ρ 1/(s−ρ). Its real part at s = σ + iω, away from the zeros, is

∂/∂σ log|ξ(σ+iω)| = ∑_ρ (σ−β) / ((σ−β)² + (ω−γ)²),  (59.5)

and the series converges absolutely because ∑_ρ |ρ|⁻² < ∞. Every zero has 0 < β < 1 [10, Ch. 3]. For σ ≥ 1 every term of (59.5) is positive. This proves the last assertion.

3 ⇒ 2: with every β = 1/2, every term of (59.5) is positive for σ > 1/2. 2 ⇒ 3: let ρ₀ = β₀ + iγ₀ be a zero of multiplicity m ≥ 1 with β₀ > 1/2. On the line ω = γ₀, ξ′/ξ (σ+iγ₀) = m/(σ−β₀) + O(1) as σ ↑ β₀, which is negative for σ in (1/2, β₀) close to β₀, contrary to statement 2. Hence no zero has β > 1/2, and by ξ(s) = ξ(1−s) (Theorem 437, item 2) no zero has β < 1/2. 1 ⇔ 3 is §11 of this paper. The implication 2 ⇒ 1 also follows directly from Theorem 71: statement 2 gives statement 3, hence Θ = 1/2; by (59.3) 𝒲_σ(f) is then the integral of a nonnegative function for every σ > 1/2, and 𝒲(f) = lim as σ ↓ 1/2 of 𝒲_σ(f) ≥ 0. ∎

**Corollary 73 (the interval between the Born amplitude and the Born probability).** The all-length theorem of §11 holds if and only if, for every real ω, |ξ(σ+iω)| is strictly increasing in σ on the interval 1/2 < σ < 1. In the entropy variable of (59.1), this is the interval of weights exp(−σ ΔS(n)/2k_B) between exp(−ΔS(n)/4k_B) = Cₙ, the Born amplitude of the McGucken Sphere's diameter readout, and exp(−ΔS(n)/2k_B) = Pₙ, its Born probability.

**Proof.** Theorem 72 and its last assertion, with Cₙ = n^(−1/2) and Pₙ = n⁻¹ from §35. ∎

### 59.3 The norm pairing of the tick-chain sum and the prime weights

The exponent derivative in Theorem 71 is necessary. The norm of the tick-chain sum of a history, without the derivative, is a different quadratic form.

**Proposition 74 (the norm pairing of the tick-chain sum; built on Theorem 2 of this paper).** Let X = e^L, aₙ = log n, and E_X = ∑_(1 ≤ n < X) n^(−1/2) U_(aₙ) on L²(ℝ), the sum of a McGucken Sphere history over the integer radius ratios n with the Born amplitude Cₙ = n^(−1/2). Then for f ∈ C_c^∞(0,L),

‖E_X f‖² = ∑_(1 ≤ m,n < X) g(log(n/m)) / √(mn).  (59.6)

Its kernel has a positive weight at the logarithm of every ratio n/m. The finite-place term ℱ(f) = −2 ∑_(2 ≤ n < X) (Λ(n)/√n) Re g(log n) of (4.2) has negative weights at the logarithms of the prime powers alone. The two are related by Theorem 2: with B_z = ∑_(n<X) n^(−z) T_(aₙ),

K_L = −B_z⁻¹ ∂_z B_z at z = 1/2 = ∑_(2 ≤ n < X) (Λ(n)/√n) T_(aₙ),

so the prime weights of the Weil form are the derivative, in the exponent z, of log B_z = ∑_(p^k < X) p^(−kz) T_(k log p) / k (§5).

**Proof.** Everything below descends from the physical expansion of x₄ at the velocity of light from every event, dx₄/dt = ic, with the McGucken Sphere's wavelength setting the action h: the shifts U_(aₙ) are the dilations of the McGucken Sphere radius by the integer ratios n (§4). Expanding the norm and using ⟨U_(aₘ) f, U_(aₙ) f⟩ = ⟨f, U_(aₙ−aₘ) f⟩ = g(log(n/m)) gives (59.6); the double sum is real because g(−a) is the complex conjugate of g(a). The second statement is Theorem 2 at z = 1/2, itself built on the multiplicative composition of the radius ratios of the McGucken Sphere (§4). ∎

### 59.4 Numerical checks

The identities of this part were checked for the triangular history of §13, L = log 16, for which 𝒲(f) = 7.125574·10⁻⁵ and |f̂(ω)|² = (sin(ωh/2)/(ωh/2))⁴, h = L/2. The middle column evaluates the right side of (59.3) from values of ζ on the line Re s = σ, by a centred difference of log|ξ| in σ with step 10⁻⁴, on |ω| ≤ 150 with mesh (σ−1/2)/8, plus a tail estimate of 1.75·10⁻⁷ from the gamma term. The right column evaluates (59.2).

| σ | Right side of (59.3) | 𝒲_σ(f) from (59.2) |
|:---|:---|:---|
| 0.7 | 0.009036401 | 0.009036422 |
| 0.6 | 0.004554402 | 0.004554425 |
| 0.5 | | 0.00007125574 |

The two columns agree to 2.3·10⁻⁸. For the same history, (59.6) with X = 16 gives ‖E_X f‖² = 10.874452 against ‖f‖² = 0.48089835, with 71 distinct ratios n/m > 1 carrying positive weight; the Weil kernel carries the 9 prime powers below 16. At the ratios 2, 3/2, 6, 4 the weights of (59.6) are 1.83343, 0.932167, 0.612372, 0.916667, and the weights of ℱ are −0.490129, 0, 0, −0.346574. The coefficient identity ∑_(d|n) μ(n/d) log d = Λ(n) behind Theorem 2 was confirmed for every n < 3000. On the grid σ − 1/2 ∈ {0.02, 0.05, 0.1, 0.25, 0.5}, ω ∈ [0, 100] with step 0.05, the smallest value found of ∂/∂σ log|ξ(σ+iω)| is 9.242·10⁻⁴, at σ = 0.52, ω = 0. These computations check the identities of Theorem 71 and Proposition 74. They are consistent with statement 2 of Theorem 72 on the grid and give no proof of it.

### 59.5 What is derived and what remains

Derived from dx₄/dt = ic in this part: the exponent σ as the coefficient of the photon-entropy increment of the McGucken Sphere in (59.1); the complete Weil form as the limit at the Born-amplitude exponent of the σ-derivative of log|ξ| for the completed zeta function of the x₄ tick chain (Theorem 71); the equivalence of the all-length theorem with the increase of |ξ(σ+iω)| in σ (Theorem 72); and that increase for every σ ≥ 1, from the Born-probability exponent upward.

What remains is the increase on 1/2 < σ < 1 (Corollary 73). The Geometric Channel of dx₄/dt = ic already carries two monotonicity theorems whose direction is fixed by the +ic orientation. Theorem 9.C of [39] states of its relative-entropy law: "The direction of monotonicity is fixed by the +ic chirality of dx₄/dt = ic (Theorem 19.5.1)." The proof of Theorem 33 of [40] states: "the Wightman spectrum condition H ≥ 0 is the positivity of the Compton winding rate about the one-way +ic direction, and reflection positivity is what that positivity looks like in the Euclidean parametrization." Corollary 73 states the all-length theorem in the same form, as a monotonicity in the exponent that multiplies the entropy increment of the expanding McGucken Sphere. A derivation of that monotonicity on 1/2 < σ < 1 from the +ic orientation, of the kind given in those two theorems, would establish the all-length theorem. A positivity property of Re(ξ′/ξ) is the subject of Lagarias [41]; the proofs of Theorems 71 and 72 above are self-contained.

## References cited in Part VII

[10] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, 2nd ed., revised by D. R. Heath-Brown, Oxford, 1986.

[39] E. McGucken, *Thermodynamics Derived from the McGucken Principle dx₄/dt = ic — A Unique, Simple, and Complete Derivation of Thermodynamics as a Chain of Theorems of the McGucken Principle of a Fourth Expanding Dimension dx₄/dt = ic along both the Geometric and Algebraic Channels of dx₄/dt = ic*, manuscript dated 13 December 2026, Theorem 10 (Photon Entropy on the McGucken Sphere) and Theorem 9.C.

[40] E. McGucken, *McGucken Standard Model Gauge Group and Higgs Sector from dx₄/dt = ic*, manuscript dated 30 November 2026, Theorems 33, 426 and 437.

[41] J. C. Lagarias, On a positivity property of the Riemann ξ-function, *Acta Arithmetica* 89 (1999), 217–234. https://doi.org/10.4064/aa-89-3-217-234
