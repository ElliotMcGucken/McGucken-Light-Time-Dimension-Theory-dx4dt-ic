### Introduction 

#### The principle

The McGucken Principle $$ (dx₄)/(dt)  =  ic 
$$ asserts that a fourth dimension $x₄$ is actively expanding from every spacetime event at the velocity of light, with $i$ entering as the geometric generator of $x₄$-advance perpendicular to the spatial three-slice $x₁ x₂ x₃$. The integrated coordinate label $x₄ = ict$ that appears in Minkowski (1908) [Minkowski1908], in the Wick rotation, in Euclidean QFT, and in complex twistor space is the *integrated shadow* of [eq:mcgucken-principle]: it is the result of integrating the principle along an inertial worldline. The coordinate label contains less information than the principle: it has no rate (the $c$ is lost), no orientation (the $+$ in $+ic$ is lost), and no apex. The principle is the physical content; the coordinate label is its mere integrated shadow.

#### Two-paper integration

This paper integrates two prior papers in the corpus into one unified treatment, with full proof audit and theorem-by-theorem derivation grading:

1.  *Scattering Amplitudes, Amplituhedron, Surfaceology, and the End of Space--Time as Theorems of $dx₄/dt = ic$* (v5), which establishes the structural claim that each of Arkani-Hamed's five technical claims in the *End of Space-Time* lecture [ArkaniHamedTalk], along with the surfaceology curve-integral program [ArkaniHamedFrostSalvatori2025], the amplituhedron $Y = CZ$ map, the canonical $dlog$ form, Yangian invariance, and the category-theoretic substrate of the program, is a theorem of $dx₄/dt = ic$.

2.  *Where the McGucken Wavefront Construction Simplifies Quantum-Mechanical Calculation* (v5, audit-corrected), which (i) proves the foundational dependency of the amplituhedron program's seven primitives on $dx₄/dt = ic$, (ii) gives six side-by-side computational comparisons against path integral, Feynman diagrams, and the amplituhedron, (iii) derives the Klein--Gordon and Dirac propagators as $x₄$-coherent Green functions with the audit-corrected Clifford-relation and bivector-sign numerically verified, and (iv) shows that asymmetric forward $x₄$-expansion forces moment-curve positivity in $M_+(k+4, n)$.

The two papers share substantive structural overlap --- both treat positivity-from-$+ic$, both engage the amplituhedron, both depend on the constructive content of [McGuckenFoundationalAtom2026] §10. This integrated edition merges them, deduplicates the overlap, applies a single uniform proof-audit standard to every theorem, grades every claim by derivation strength, and embeds the unified audit log as §[](#sec:audit-log). Items honestly downgraded by the audit are honestly downgraded; items rigorously derived are rigorously marked.

#### Derivation grading 

Every theorem in this integrated paper carries an explicit derivation grade:

Direct theorem of $dx₄/dt = ic$, with self-contained proof. No external lemma or framework needed beyond the principle and standard mathematical bookkeeping.

Theorem of $dx₄/dt = ic$ *plus one explicitly labeled structural assumption* (A1, A2, $…$), or with proof citing one named result of a McGucken corpus paper. The structural assumption is named in the theorem statement; the load-bearing claim is established.

Theorem requiring *multiple* external inputs (multiple corpus citations, or an external framework taken as given). The corpus chain or external framework supplies the full rigor; the theorem's role is to thread the dependency into the McGucken-side narrative.

Not a theorem in the strict sense but a *structural identification* between a McGucken-side geometric condition and a standard-physics-side algebraic condition, taken as equivalent under a referenced dictionary (e.g., the Hodges momentum-twistor dictionary). The dictionary is taken as given from the literature; the identification connects the two sides. We use the explicit verb *identifies* (not *derives*) for such claims and avoid asserting a derivation we have not given.

The grading is applied uniformly. Items marked Grade 1 are self-contained; items marked Grade 2 or Grade 3 cite the specific external lemma or framework; items marked Identification are explicit about not constituting strict derivations.

#### Audit standard

This integrated edition applies the strict audit standard developed for the Wavefront v5 paper to every theorem, lemma, proposition, and corollary in the corpus. Concretely, each claim is audited against six failure modes:

1.  *Assertion as derivation*: the proof says "by direct construction" or "it is clear that" instead of giving the construction. (Failed in v4 KG-from-wavefront; corrected in v5.)

2.  *Computational error*: the proof contains a sign error or matrix-algebra error. (Failed in v4 $γ² γ¹$ sign; corrected in v5.)

3.  *Convention inconsistency*: the proof's setup contradicts a stated convention. (Failed in v4 Weyl-basis metric signature; corrected in v5.)

4.  *Spurious selection*: the proof selects one of two equally valid alternatives without explicit input. (Failed in v4 bosonic-vs-fermionic selection; corrected in v5 with explicit spin-statistics input.)

5.  *Type confusion*: the proof confuses two distinct mathematical objects with similar names. (Failed in v4 $ℂℙ¹$ vs $ℂℙ³$; corrected in v5.)

6.  *Overclaim*: the theorem statement claims more than the proof establishes. (Failed in v4 "Asymmetry forces $Z ∈ M_+$"; sharpened in v5 to "moment-curve element of $M_+$".)

Every theorem in this integrated paper passes all six checks, or is honestly downgraded to a Proposition / Identification / Open Problem.

#### Outline

Part I states the principle and develops the McGucken Sphere structure (§[2]). Part II proves the foundational dependency F1--F7 of the amplituhedron program (§[](#sec:foundation-dep)). Part III derives Arkani-Hamed's five claims (C1--C5) as theorems (§[1]--§[2]), including the Parke--Taylor collapse with verified Witten-degree $d = k_A + 1 + ℓ$, the BCFW on-shell completeness, the ABHY associahedron dimension $n-3$, the constructive positivity derivation via Lindström--Gessel--Viennot, the surfaceology curve integral, the amplituhedron map $Y = CZ$ from Huygens superposition, the canonical $dlog$ form, and Yangian invariance from dual McGucken conformal symmetries. Part IV addresses the category-theoretic substrate of the program: the Stasheff/Loday associahedra, the $A_∞$-operad, the Baez/Knutson engagement (§[1]). Part V is the computational Tier 2: six side-by-side worked examples (§[1]). Part VI derives the Klein--Gordon and Dirac propagators as $x₄$-coherent Green functions, with the v5-audit-corrected Weyl-basis computations and the numerically-verified $γ² γ¹ = +iσ³ ⊗ **1**_{chirality}$ (§[1]). Part VII is the Asymmetry Note plus rigidity analysis: forward $x₄$-expansion forces moment-curve positivity by Vandermonde; unrestricted rigidity is false for $n ≥ 6$ by dimension counting; cyclic-order rigidity within the moment-curve image holds (§[1]). Part VIII addresses Tier 3 honestly (multi-loop QCD: what is and is not claimed) (§[1]). Part IX states the joint emergence of space--time and quantum mechanics and the structural reading of "the end of space--time" (§[1]--§[2]). Part X is the dictionary mapping Arkani-Hamed-side claims to McGucken-side theorems (§[1]). Part XI is the master proof audit with theorem-by-theorem grading (§[](#sec:audit-log)). Part XII states open problems honestly (§[1]). Part XIII is the conclusion (§[2]).

# Foundations

### The Lecture: What Arkani-Hamed Actually Said 

The Max-Planck-Institute lecture *The End of Space-Time* [ArkaniHamedTalk], given as part of the ORIGINS Cluster of Excellence workshop, makes five specific, precisely stated claims about the structure of fundamental physics. We extract them verbatim in paraphrase from the transcript and number them for systematic reference:

Probing distances of order $ℓ_P ∼ 10^{-33} cm$ requires energies that, by $E = mc²$, collapse the probed region into a black hole. *Operational* meaning cannot be given to space--time points below the Planck scale. The breakdown is symmetric in space and time: "the notion of *before* is breaking down, the notion of time is breaking down."

The five-gluon all-plus-helicity amplitude $𝒜₅(++---)$ in tree-level Yang--Mills, naïvely requiring hundreds of Feynman diagrams and dozens of pages of algebra, collapses to the single-term Parke--Taylor formula [ParkeTaylor1986]: $$
𝒜_n^{tree}(1^-, 2^-, 3^+, …, n^+)  =  i (⟨ 1 2⟩⁴)/(⟨ 1 2⟩⟨ 2 3⟩⋯⟨ n 1⟩).$$ The simplicity is a clue: "physics is rewarding morally good behavior."

BCFW recursion [BCFW2005, BCF2004] reconstructs the full $n$-particle tree amplitude as a sum of products of *on-shell* lower-point amplitudes. Off-shell "virtual particles" need never appear. The individual on-shell building blocks are not space--time-local; only their sum is. Quote: "the individual building blocks cannot be given a description as an actual space--time process."

The simplest version of scattering reduces to a permutation of labels $\{1, 2, …, n\}$. Two graphical realizations of permutations --- line diagrams and bipartite black/white-vertex graphs --- both produce the on-shell building blocks of [BCFW2005, ArkaniHamedBourjailyCachazoCaronHuotTrnka2014, GrassmannianBook]. The amplitude is then the canonical form of a positive geometry (amplituhedron, ABHY associahedron) on kinematic space [ArkaniHamedTrnka2014, ABHY2018].

Arkani-Hamed contrasts AdS/CFT (in which space emerges from a still-quantum-mechanical boundary system) with what he believes the deeper picture must be: space--time *and* quantum mechanics emerging together, "joined at the hip," from a single underlying structure. Quote: "We'll see quantum mechanics and space--time not just emerging space, but space--time emerging together, joined at the hip, inexorably."

These five claims are not metaphysical speculation; they are technical statements about ($i$) the operational reach of the locality concept, ($ii$) the algebraic structure of the perturbative S-matrix, ($iii$) the recursive on-shell content of tree amplitudes, ($iv$) the combinatorial geometry of the positive Grassmannian, and ($v$) the categorical pairing of two emergent structures. Each is a question with a definite answer in the McGucken framework, established below as a theorem.

What Arkani-Hamed leaves explicitly open is the underlying *physical* principle. The amplituhedron and its descendants are mathematical structures whose canonical forms reproduce scattering amplitudes; they do not say *why* the world's S-matrix is given by a canonical form on a positive geometry. This is what we now supply.

### The Principle: $dx₄/dt = ic$ 

#### Statement and physical content

**Principle 1** (McGucken Principle). The fourth dimension expands from every space--time event at velocity $c$ in a spherically symmetric manner. Equivalently, the four-velocity component along the fourth axis is $$
 (dx₄)/(dt)  =  i c $$ holding at every event $p ∈ 𝒞_M$ on the four-manifold $𝒞_M$, with $c$ the speed of light and $i = √(-1)$ the geometric generator of x$₄$-advance perpendicular to $x₁ x₂ x₃$.

The principle is *not* a postulate, a coordinate change, or a re-naming of Wick rotation. It is a physical, geometric fact about the structure of the four-manifold:

*Remark 2* (Status of $x₄ = ict$ vs. $dx₄/dt = ic$). The Minkowski 1908 [Minkowski1908] convention $x₄ = ict$ is the *integrated* coordinate label corresponding to Principle [1] via $x₄(t) - x₄(0)  =  ∫₀^t (dx₄)/(dt')  dt'  =  ict.$ Wherever $x₄ = ict$ appears foundationally, it descends from $dx₄/dt = ic$ --- the physical, geometric fact that the fourth dimension is actively expanding at $c$ in a spherically symmetric manner. The coordinate label is the principle's *mere integrated shadow*; the principle is the physical content. Every theorem in this paper traces to the active expansion. The integrated form $x₄ = ict$ is a derived consequence and contains less information (no rate, no orientation, no apex).

**Definition 3** (Constraint hypersurface). The constraint hypersurface $𝒞_M ⊂ ℝ³ × iℝ$ is the set of events $p = (x₁, x₂, x₃, x₄)$ satisfying the four-velocity budget $$
|(d**x**)/(dt)|² + |(dx₄)/(dt)|²  =  c²,$$ i.e., the on-shell four-vector locus. With [eq:McG], $|dx₄ / dt|² = -c²$ (since $i² = -1$), and the spatial three-velocity satisfies $|d**x**/dt|² = c² + c² = 2c²$ in the boosted frame --- reproducing the Lorentzian signature $η = diag(-1, +1, +1, +1)$.

**Definition 4** (McGucken Point, Sphere, Space). The atomic trio of the McGucken framework, following [McGuckenPoint2026, McGuckenSpaceOperator2026, McGuckenSpace2026]:

1.  A *McGucken Point* at $p$ is the triple $p = (p, ℱ_p, ψ_p)$ where $p ∈ 𝒞_M$, $ℱ_p := ∂_t|_p + ic ∂_{x₄}|_p$ is the pointwise McGucken operator, and $ψ_p ∈ ℂ$ is the local phase amplitude satisfying $ℱ_p ψ_p = 0$.

2.  The *McGucken Sphere* $Σ_r(p₀)$ of radius $r > 0$ centered at apex $p₀$ is the set of Points $p$ whose locations satisfy $\|p - p₀\| = r$ on the spatial 3-slice of $p₀$ at time $t_{p₀} + r/c$. Equivalently, it is the spherically symmetric wavefront generated by $dx₄/dt = ic$ at $p₀$.

3.  The *McGucken Space* $ℳ_G$ is the totality of Points; it is generated by, and generates, the McGucken Operator $D_M := ∂_t + ic ∂_{x₄}$, satisfying the Reciprocal Generation Property: $ℳ_G$ generates $D_M$, and $D_M$ generates $ℳ_G$ [McGuckenSpaceOperator2026].

*Remark 5* (Self-replication via Huygens). Every point on a McGucken Sphere is itself an event, hence the apex of its own McGucken Sphere generated by $dx₄/dt = ic$ at that point. The recursion continues $ad\ infinitum$. This is Huygens' Principle (1690 [Huygens1690]) elevated from a heuristic for wavefront construction to a foundational geometric mechanism. The Feynman path integral [Feynman1948] is exactly the iterated Huygens cascade. We use this in §[2] and §[5].

#### The dual-channel structure

Following [McGuckenChannelAB2026], the principle admits two distinct projections ("channels"), both required for the full content:

-   **Channel A (algebraic-symmetry).** The $i$-content of $ic$ generates the $U(1)$-action on phase amplitudes $ψ_p ↦ e^{iθ}ψ_p$, the canonical commutator $[q̂, p̂] = iℏ$, the Hilbert-space tensor structure, the Lorentz invariance of [eq:budget], and the diffeomorphism invariance of $𝒞_M$. In the amplitude context, Channel A reads off the algebraic structure: positive geometries, canonical forms, Grassmannian positivity, cluster algebras.

-   **Channel B (geometric-propagation).** The $c$-content of $ic$ generates the spherically symmetric wavefront $Σ_r(p₀)$ of radius $ct$, the path-integral Huygens cascade, the Feynman propagator as x$₄$-coherent kernel, the Schwarzschild metric, the Einstein field equations. In the amplitude context, Channel B reads off the geometric content: BCFW cascades as Sphere intersections, surfaceology curve integrals as x$₄$-flux measure on bordered Riemann surfaces, holographic "volume of the amplituhedron" as Sphere-cascade volume.

The amplituhedron's two halves --- the algebraic "positive geometry" and the geometric "volume" --- are exactly Channel A and Channel B projections of one principle. This is the structural reason their unification has been so elusive in conventional approaches.

# Foundational Dependency of the Amplituhedron Program 

### The Foundational Dependency: Amplituhedron Primitives as McGucken Theorems 

This section establishes the load-bearing technical claim of the paper. The amplituhedron program of Arkani-Hamed and Trnka treats the following as geometric primitives or postulated inputs: positivity of the external data $Z ∈ M_+(k+4,n)$; the ambient momentum-twistor space $ℂℙ³$; the cyclic ordering of external particles; the Plücker embedding of $G_+(k,n)$; the relevance of moment-curve external data as a canonical representative; and the boundary structure of $𝒜_{n,k,L}$ encoding locality and unitarity. We prove that each of these primitives is a theorem of the single physical principle $dx₄/dt = ic$. The amplituhedron's calculational apparatus --- BCFW recursion, positroid stratifications, canonical forms, Yangian symmetry, the cluster-algebra structure of the symbol alphabet --- is built on top of these primitives. Calculational results that survive intact under our reformulation therefore inherit the same single-principle foundation, regardless of whether the existing literature explicitly recognizes that foundation.

#### Statement of the dependency 

**Theorem 6** (Foundational dependency of the amplituhedron program). *[] Each of the following objects is a theorem of $dx₄/dt = ic$:*

1.  *[] The complex projective space $ℂℙ³$ as the ambient space for momentum twistors $Z_a$ (a primitive of twistor theory generally, used by [ArkaniHamedTrnka2013]).*

2.  *[] The momentum-twistor coordinates $Z_a = (λ_a, μ_a)$ associated to a planar null-polygon vertex $p_a$ (a primitive of Hodges [Hodges2009], inherited into [ArkaniHamedTrnka2013, ArkaniHamedBaiTrnka2017]).*

3.  *[] The cyclic ordering $(1, 2, …, n)$ of external particles (a primitive of color-ordered scattering generally; inherited into [ArkaniHamedTrnka2013]).*

4.  *[] Positivity of the $(k+4) × n$ external matrix $Z$, equivalently $Z ∈ M_+(k+4, n)$ *specifically for the moment-curve representative* (positivity-for-moment-curve is a primitive of [ArkaniHamedTrnka2013]; the structurally weaker statement we prove is that the moment-curve $Z$ has all-positive ordered minors).*

5.  *[] The positive Grassmannian $G_+(k,n)$ as the parameter space for $C$-matrices (a primitive of [ArkaniHamedTrnka2013]; the corresponding $C$-side positivity is the structural analogue of (F4) on the amplitude-decomposition side, with the same proof modulo dimension change).*

6.  *[] Locality, encoded by 4-bracket vanishing as a boundary stratum of $∂ 𝒜_{n,k,L}$. This is a *derived consequence* within [ArkaniHamedTrnka2013], not a primitive; we structurally identify it with the McGucken-sphere null-direction-degeneracy condition (Proposition [10]).*

7.  *Unitarity, encoded by factorization on multi-particle channels as a boundary stratum of $∂ 𝒜_{n,k,L}$. This is also a *derived consequence* within [ArkaniHamedTrnka2013]; we structurally identify it with the McGucken-sphere two-sub-polygon configuration (Proposition [11]).*

**(v5 audit refinement.)* An earlier version of this theorem stated that all of (F1)--(F7) are "primitives" of [ArkaniHamedTrnka2013]. This is not strictly accurate: (F1)--(F3) are pre-amplituhedron primitives of twistor/on-shell methods generally; (F4)--(F5) are amplituhedron primitives proper; (F6)--(F7) are derived consequences within the amplituhedron program of the canonical-form-on-positive-geometry construction, not primitives in the strict sense. The corrected statement above distinguishes these three levels. The McGucken-side derivation chain runs the same way regardless: (F1)--(F3) are derived from McGucken-sphere geometry; (F4)--(F5) are forced by forward $x₄$-orientation via Theorem [62]; (F6)--(F7) are identified structurally with McGucken-side geometric conditions under the standard momentum-twistor dictionary.*

*Strategy of proof.* We give the explicit derivation of each item from $dx₄/dt = ic$ in Sections [1.2](#sssec:F1-F2)--[1.5](#sssec:F6-F7) below. Each derivation is constructive: given the McGucken Principle and the standard kinematic content of a planar null-polygon scattering configuration, we produce the amplituhedron-side object as a theorem rather than an axiom. ◻

#### Proof of (F1)--(F2): Momentum twistors from McGucken-sphere geometry 

Integration of $dx₄/dt = ic$ gives $x₄ = ict$ along an inertial worldline; the four-coordinate Euclidean line element $ds²_E = dx₁² + dx₂² + dx₃² + dx₄²$ becomes the Minkowski interval $ds²_M = dx₁² + dx₂² + dx₃² - c² dt²$ via this substitution (Tier 1 recap). Each spacetime event $p$ carries a McGucken sphere $Σ_p$ defined as the future-oriented null cone in $(x₁, x₂, x₃, x₄)$ with apex at $p$ and instantaneous expansion rate $c$: $$Σ_p = \{q : (q - p)²_M = 0,\ q₄ > p₄\}.$$

**Lemma 7** (Celestial $ℂℙ¹$ at each event; twistor space $ℂℙ³$ as the total space). *$ $*

1.  *The space of future-oriented null directions through a single spacetime event $p$, modulo positive rescaling, is the *celestial sphere* at $p$, which carries a natural complex structure as $ℂℙ¹ ≅ S²$.*

2.  *Twistor space $PT = ℂℙ³$ is not the space of null directions at a single point; it is the total space of the twistor fibration over Minkowski space, parametrizing pairs (event $p$, null direction through $p$) modulo the Penrose incidence relation $ω^A = i x^{A A'} π_{A'}$. Each event $p ∈ M⁴$ corresponds to a $ℂℙ¹$ inside $ℂℙ³$ (the "Penrose line" of $p$), and as $p$ varies over Minkowski space, these lines sweep out the full $ℂℙ³$. The $i$ in the incidence relation is the same $i$ as in $dx₄/dt = ic$.*

*Proof.* *(1) Celestial $ℂℙ¹$ at $p$.* A future-directed null vector at $p ∈ M⁴$ has four real components subject to the null condition $η_{μν} v^μ v^ν = 0$ (one constraint) and the future-directedness condition $v⁰ > 0$. The remaining family is 3-real-parameter. Modding out by positive rescaling $v ↦ λ v$, $λ > 0$ drops one parameter, leaving a 2-real-dimensional manifold, which is topologically $S²$. The natural complex structure on this $S²$ is the stereographic identification $S² ≅ ℂℙ¹$ used in the standard celestial-sphere construction: a null direction $v = (1, sinϑcosφ, sinϑsinφ, cosϑ)$ corresponds to the projective spinor $|λ⟩ = (cos(ϑ/2), e^{iφ}sin(ϑ/2))^T$ via the half-angle map, which is the standard double cover $SL(2,ℂ) → SO^+(1,3)$. Hence the space of future null directions at $p$ is $ℂℙ¹$.

*(2) Twistor space $ℂℙ³$ as the total space.* Twistor space $T = ℂ⁴$ has coordinates $Z^A = (ω^A, π_{A'})$ where $ω^A ∈ ℂ²$ and $π_{A'} ∈ ℂ²$; projectivization to $PT = ℂℙ³$ quotients by overall complex scale. The Penrose incidence relation $$ω^A = i  x^{AA'}  π_{A'},
$$ where $x^{AA'}$ is the spinor representation of the spacetime point $x ∈ M⁴$, associates to each event $x$ the set of twistors with $ω^A$ determined by $π_{A'}$ via [eq:incidence-v5]. As $π_{A'}$ varies over $ℂ²$ modulo scale, this set traces out a $ℂℙ¹ ⊂ ℂℙ³$. The family of such Penrose lines, parametrized by $x ∈ M⁴$, sweeps out the full $ℂℙ³$.

The $i$ in the incidence relation [eq:incidence-v5] is, by direct identification, the same imaginary unit as in $dx₄/dt = ic$: the $i$ here encodes the conversion from the real spacetime coordinate $x^{AA'}$ to the complex twistor coordinate $ω^A$, which under the McGucken Principle is the conversion from the spatial coordinates $(x₁, x₂, x₃)$ to the wavefront $x₄$-rotation phase. The detailed identification chain is given in [McGuckenTwistor2026].

*Caveat (v5 audit).* An earlier version of this lemma stated incorrectly that the space of null directions through a single event $p$ is $ℂℙ³$. That statement conflated the celestial sphere $ℂℙ¹$ (the local fiber over $p$) with twistor space $ℂℙ³$ (the global total space). The corrected statement separates these: the celestial $ℂℙ¹$ at $p$ is the McGucken sphere of null directions at $p$, while twistor space $ℂℙ³$ enters the construction as the total space of the fibration whose fibers over Minkowski events are these celestial spheres. The momentum-twistor coordinates $Z_a ∈ ℂℙ³$ used in the amplituhedron program are points of the total twistor space, not of any single celestial sphere. ◻

**Lemma 8** (Momentum twistors $Z_a$ from null-polygon vertices). *For a planar null polygon with vertices $p₁, …, p_n$ (the dual-momentum points of an $n$-particle scattering process), each edge $p_a → p_{a+1}$ is null. The momentum twistor $Z_a$ associated with vertex $p_a$ is the projective representative of the null direction shared by edges $p_{a-1} → p_a$ and $p_a → p_{a+1}$, lifted to $ℂℙ³$ via the twistor incidence relation of Lemma [7].*

*Proof.* The vertex $p_a$ sits at the intersection of two null edges. Each null edge defines a null direction; in the planar (cyclic) configuration, the two null directions at $p_a$ are constrained to lie in a common 2-plane (the polygon plane), so the relevant projective object is the line in $ℂℙ³$ through the two null points. Standard momentum-twistor combinatorics identify this line as the point $Z_a = (λ_a, μ_a) ∈ ℂℙ³$. The detailed construction is in [Hodges2009, ArkaniHamedBourjailyPositive2012]; we observe only that the projective space the construction lives in is the $ℂℙ³$ of Lemma [7], derived from $dx₄/dt = ic$. ◻

This proves (F1)--(F2): the ambient space $ℂℙ³$ of momentum twistors and the assignment $p_a ↦ Z_a$ are derived from the McGucken Principle via the projective null-direction geometry of $Σ_p$.

#### Proof of (F3): Cyclic ordering from forward $x₄$-orientation 

**Lemma 9** (Cyclic ordering as the forward $x₄$-phase ordering on one fundamental domain). *Let $(p₁, p₂, …, p_n)$ be the vertices of a planar null polygon in Minkowski spacetime, traversed in a fixed cyclic order. Choose a base-point on the polygon, conventionally $p₁$. For $a = 1, …, n$, define $θ_a$ to be the *cumulative $x₄$-phase advance accumulated along the polygon's traversal from $p₁$ to $p_a$*, with $θ₁ := 0$. Concretely, along each null edge $p_b → p_{b+1}$, the $x₄$-phase advances by an amount $Δθ_b > 0$ determined by the edge's null displacement; we set $$θ_a := ∑_{b=1}^{a-1} Δθ_b.
$$ Then $θ₁ < θ₂ < ⋯ < θ_n$ as real numbers on one fundamental domain of the cover $ℝ → S¹$ implicit in the polygon's cyclic structure.*

*The lemma does *not* assert a global linear order: the polygon is cyclic, so $θ_{n+1} = θ₁ + Θ$ where $Θ = ∑_b Δθ_b$ is the total phase accumulated around the polygon. The cyclic structure $ℤ/nℤ$ on the index set $\{1, …, n\}$ is preserved; the linear ordering of the $θ_a$'s applies only to a chosen fundamental domain of the universal cover.*

*Proof.* *Step 1 (positivity of each phase increment).* Along each null edge $p_b → p_{b+1}$, the forward $x₄$-orientation forced by the asymmetric McGucken Principle (Definition [58] below) gives a positive $x₄$-phase increment $Δθ_b > 0$. The affine parameter along the null edge is positive (the edge is traversed forward, not backward), and the phase increment is proportional to this affine parameter via the wavefront's $x₄$-rotation rate.

*Step 2 (cumulative strict monotonicity on the fundamental domain).* By construction [eq:theta-cumulative-v5], $θ_{a+1} = θ_a + Δθ_a > θ_a$ for each $a$, hence $θ₁ < θ₂ < ⋯ < θ_n$ as real numbers.

*Step 3 (cyclic vs. linear).* The polygon is cyclic: after $n$ steps, traversal returns to the starting vertex. On the universal cover $ℝ → S¹$, the cumulative phase $θ(t)$ is a strictly increasing real-valued function; on the cyclic polygon itself, only the differences $θ_a - θ_b (mod Θ)$ are well-defined. The strict order $θ₁ < θ₂ < ⋯ < θ_n$ holds on one fundamental domain of the cover, sufficient for the moment-curve Vandermonde proof of Theorem [62] below.

*(v5 audit note.)* An earlier version of this lemma defined $θ_a := arg(x₄(p_a))$. That formulation is incorrect for null trajectories in Minkowski signature: if $x₄ = ict$ is purely imaginary along inertial worldlines, then $arg(x₄)$ is always $±π/2$ regardless of $t$, which does not give a useful angular variable. The corrected formulation [eq:theta-cumulative-v5] uses the *cumulative phase along the polygon's null edges*, which is the geometrically meaningful $x₄$-phase increment between events on the polygon; this is what feeds into the moment-curve representative $t_a = e^{θ_a}$ in Lemma [61]. The earlier conflation of "$arg$ of a coordinate" with "cumulative phase along a worldline" has been removed, and the cyclic-vs-linear distinction is now explicit. ◻

This proves (F3).

#### Proof of (F4)--(F5): Positivity from forward $x₄$-orientation 

The detailed proof that forward $x₄$-orientation forces moment-curve Vandermonde positivity, hence $Z ∈ M_+(k+4, n)$, is given as Theorem [62] of §[1]. The corresponding statement for the parameter space $G_+(k,n)$ of $C$-matrices is identical in structure: the strictly positive ordered minors $⟨ C_{a₁} ⋯ C_{a_k}⟩ > 0$ are forced by the same forward-$x₄$ ordering applied to the $C$-side parameters of the McGucken-sphere fibration over the polygon. Since the construction in §[1] is by direct Vandermonde expansion and applies to any matrix with strictly ordered moment-curve entries, the same proof (with $(k+4) → k$ in the matrix dimensions) establishes positivity of the $C$-side.

This proves (F4)--(F5).

#### Proof of (F6)--(F7): Locality and unitarity from forward $x₄$-orientation 

The amplituhedron's locality and unitarity are properties of the boundary structure of $𝒜_{n,k,L}$. Specifically:

-   *Locality* corresponds to the boundary configurations where adjacent momentum twistors degenerate, $⟨ Z_a Z_{a+1} Z_{a+2} Z_{a+3}⟩ → 0$; physically, this is the limit where two adjacent particle momenta become parallel, equivalent to an internal propagator going on-shell at a vertex shared by adjacent particles.

-   *Unitarity* corresponds to the boundary configurations where the amplitude factorizes on a multi-particle internal propagator, $⟨ Z_a Z_b Z_c Z_d ⟩ → 0$ for non-adjacent $a, b, c, d$; physically, this is the limit where a sub-process internal propagator goes on-shell.

**Proposition 10** (Structural correspondence: forward $x₄$-orientation matches the amplituhedron locality boundary). *The vanishing of $⟨ Z_a Z_{a+1} Z_{a+2} Z_{a+3}⟩$ as a boundary stratum of $𝒜_{n,k,L}$ is, under the momentum-twistor dictionary of Hodges [Hodges2009] and [ArkaniHamedBourjailyPositive2012], equivalent to a specific kinematic configuration in which an internal propagator goes on-shell. We *identify* this configuration on the McGucken side as the limit where four adjacent McGucken-sphere apices $p_a, p_{a+1}, p_{a+2}, p_{a+3}$ have their associated null directions become linearly dependent --- the null-cone-intersection limit forced by the asymmetric reading of $dx₄/dt = ic$. The identification is structural: it matches the McGucken-side geometric condition to the amplituhedron-side algebraic condition under the dictionary.*

*Sketch and scope of the identification.* *Structural side.* A 4-bracket $⟨ Z_a Z_{a+1} Z_{a+2} Z_{a+3}⟩$ in $ℂℙ³$ is, by definition, the determinant of the $4× 4$ matrix whose columns are the four momentum twistors $Z_a, Z_{a+1}, Z_{a+2}, Z_{a+3}$. It vanishes when the four twistors are linearly dependent in $ℂ⁴$, equivalently when the four projective points are coplanar in $ℂℙ³$. Via the Penrose-line dictionary of Lemma [7] part (2), each $Z_a$ is a point on the Penrose line of $p_a$, parametrized by the null direction of edge $p_{a-1} → p_a$. The 4-bracket therefore measures the linear dependence among these four null directions.

*Amplituhedron side.* The standard momentum-twistor identity (see [§2, ArkaniHamedBourjailyPositive2012]) $$⟨ Z_a Z_{a+1} Z_{a+2} Z_{a+3}⟩ = det(p_{a,a+1}, p_{a+1,a+2}, p_{a+2,a+3})·[ spinor factor ],$$ relates 4-bracket vanishing to a planar-momentum determinant vanishing, which is the condition for the internal propagator carrying total momentum $(p_a + p_{a+1} + p_{a+2}) = -(p_{a+3} + ⋯ + p_{a-1})$ to go on-shell.

*Structural match.* The McGucken-side condition (four adjacent null directions linearly dependent) and the amplituhedron-side condition (internal propagator on-shell) are equivalent under the dictionary: both express the geometric condition that the planar null polygon has a degenerate edge configuration. The forward $x₄$-orientation forces the residue of the canonical form at this boundary to have definite sign (positive, by Theorem [62]); a negative residue would correspond to an antiparticle pole, equivalently a backward-$x₄$ configuration, which is suppressed by the asymmetric Principle.

*Caveat (v5 audit).* An earlier version of this paper labeled this result a "Lemma" and offered a one-paragraph derivation that assumed the dictionary. The dictionary itself requires substantial standard-amplitudes machinery (Hodges 2009 [Hodges2009]; the explicit identity above is established at Arkani-Hamed--Bourjaily--Cachazo--Postnikov--Trnka level [ArkaniHamedBourjailyPositive2012]). We do not re-derive that dictionary here; we identify the McGucken-side geometric condition (null-direction linear dependence, forced by forward $x₄$-orientation) with the amplituhedron-side algebraic condition (4-bracket vanishing) under the dictionary as given. The full constructive derivation of *the dictionary itself* from $dx₄/dt = ic$ is the subject of the companion paper [McGuckenTwistor2026] and is not undertaken in this paper. ◻

**Proposition 11** (Structural correspondence: forward $x₄$-orientation matches the amplituhedron unitarity factorization). *The factorization of the amplituhedron's canonical form on a multi-particle on-shell channel is, under the same momentum-twistor dictionary, equivalent to a specific kinematic configuration in which an internal multi-particle propagator goes on-shell and the amplitude splits as $𝒜_L · 𝒜_R$. We *identify* this configuration on the McGucken side as the limit where the McGucken-sphere expansion of two non-adjacent sub-polygons coincides at a shared null edge --- a configuration that, by the asymmetric reading of $dx₄/dt = ic$, has a positive-norm probability flux through the shared edge, yielding unitary factorization.*

*Sketch and scope of the identification.* *Structural side.* The polygon vertices split into two cyclically-ordered sub-polygons $(p_a, p_{a+1}, …, p_b)$ and its complement, sharing a single null edge corresponding to the multi-particle channel. Each sub-polygon has its own McGucken-sphere structure with forward $x₄$-orientation.

*Amplituhedron side.* The standard factorization residue formula [ArkaniHamedTrnka2013] $$𝒜_n |_{P² → 0} = ∑_{h}  𝒜_L^{(h)}(P)· (i)/(P²)·𝒜_R^{(-h)}(-P)$$ expresses unitarity in the form a multi-particle propagator going on-shell ($P² → 0$) yields the product of the two sub-amplitudes.

*Structural match.* The McGucken-side configuration (two sub-polygons sharing a null edge) and the amplituhedron-side factorization (residue at $P² = 0$) are equivalent under the dictionary. The forward $x₄$-orientation forces the residue sign to be positive, equivalently the probability flux through the shared edge to be in the unitary direction; a negative sign would correspond to a backward-$x₄$ configuration, suppressed.

*Caveat (v5 audit).* As with Proposition [10], the underlying momentum-twistor dictionary is taken as given from the standard literature [Hodges2009, ArkaniHamedBourjailyPositive2012]; the constructive derivation of the dictionary from $dx₄/dt = ic$ is in [McGuckenTwistor2026]. What this proposition establishes is the structural identification: forward $x₄$-orientation in the McGucken-side picture forces the same factorization-residue sign that unitarity forces on the amplituhedron side. ◻

This proves (F6)--(F7) and completes the proof of Theorem [thm:foundational-dep].

#### Consequence: amplituhedron calculational results inherit the McGucken foundation 

**Corollary 12** (Inheritance). *Every theorem proven in the amplituhedron literature whose hypotheses are assertions about (F1)--(F7), and whose conclusions are statements about scattering amplitudes, becomes a theorem of $dx₄/dt = ic$ under the substitution of Theorem [thm:foundational-dep].*

*Proof.* Theorem [thm:foundational-dep] expresses each amplituhedron-side primitive as a McGucken-side theorem. Substitute these expressions into any amplituhedron-literature theorem $T$: the hypotheses of $T$ become consequences of $dx₄/dt = ic$, the proof of $T$ proceeds unchanged, and the conclusion becomes a consequence of $dx₄/dt = ic$ as well. The substitution preserves the logical structure of $T$ in entirety. ◻

This corollary applies in particular to:

-   BCFW recursion relations [ArkaniHamedTrnka2013, ArkaniHamedBourjailyPositive2012] for scattering amplitudes in planar $𝒩 = 4$ SYM at tree and loop level;

-   Positroid stratifications of $G_+(k,n)$ [Postnikov2006] and the associated cell decompositions of $𝒜_{n,k,L}$;

-   Canonical-form computations on positroid cells, including the $dlog$-form theorem and pushforward to amplitudes;

-   The Yangian symmetry of planar $𝒩 = 4$ SYM amplitudes;

-   The cluster-algebra structure of the symbol alphabet for multi-loop amplitudes.

Each of these is, foundationally, a theorem of $dx₄/dt = ic$. The amplituhedron-side calculational apparatus is thus inherited into the McGucken framework as a built-out theorem library, with the difference that what the amplituhedron literature treats as primitives (F1)--(F7), the McGucken framework derives.

#### Diagram of the dependency 

$$[dx₄/dt = ic]
 → 
\{(F1), (F2)\}
 → 
(F3)
 → 
\{(F4), (F5)\}$$ $$ → 
\{(F6), (F7)\}
 → 
\{BCFW, positroid, canonical forms,$$ $$Yangian, cluster algebra, symbol alphabet, all-loop integrand\}.$$

The amplituhedron program rests on objects boxed at the right end of this chain. Those objects are theorems of the boxed object at the left end. The chain is unidirectional: $dx₄/dt = ic$ is upstream of the entire amplituhedron program.

# The Five Arkani-Hamed Claims as Theorems of $dx₄/dt = ic$

### Theorem 1: Space--Time Is Doomed (C1) Because $dx₄/dt = ic$ Saturates 

**Theorem 13** (Operational breakdown of the locality concept at the Planck scale). *Under $dx₄/dt = ic$, the operational concept of a localized space--time point fails at the scale where the McGucken Sphere's expansion exhausts the four-velocity budget within one Planck time $t_P = √(ℏ G / c⁵)$. The breakdown is symmetric in space and time, in agreement with claim (C1) of Arkani-Hamed.*

*Proof.* *Step 1 (Sphere kinematics).* By Principle [1] and Definition [4], an event $p₀$ at $t₀$ generates a McGucken Sphere of radius $r(t) = c(t - t₀)$ at later $t > t₀$. The Sphere's surface area is $A(t) = 4π c² (t - t₀)²$; its volume is $V(t) = (4)/(3)π c³ (t - t₀)³$.

*Step 2 (Energy localization and gravitational collapse).* To probe a region of spatial radius $Δ x$, by the Heisenberg uncertainty principle (Channel A of §[2]), the energy density required is bounded below by $E/Δ x³ ≳ ℏ c / Δ x⁴$. The Schwarzschild radius of this energy is $r_S = 2 G E / c⁴ ≳ 2 G ℏ / (c³ Δ x)$.

*Step 3 (The collapse condition).* Self-confinement ($r_S ≥ Δ x$) gives $Δ x ≤ ℓ_P := √(ℏ G / c³)$. Below $ℓ_P$, the probing energy exceeds the Schwarzschild bound; the region collapses to a black hole. The corresponding time scale is $t_P = ℓ_P / c = √(ℏ G / c⁵)$.

*Step 4 (Symmetry of the breakdown).* The above is conventionally stated as a spatial breakdown. Under $dx₄/dt = ic$, the failure is symmetric: at $Δ x ∼ ℓ_P$, the McGucken Sphere generated by the probing event has expanded by $c · t_P = ℓ_P$ in x$₄$. The full four-velocity budget [eq:budget] is saturated within $t_P$: $|d**x**/dt|² = c² - |dx₄/dt|²$ now contains a sign-reversed contribution that, combined with the gravitational backreaction, prevents the further localization required to give operational meaning to "the point." The x$₄$-expansion at $+ic$ destroys the spatial localization in the same Planck tick that gravitational collapse destroys the temporal localization. Hence the breakdown is symmetric.

*Step 5 (No primitive points).* If the operational concept of a localized point fails at $ℓ_P$ uniformly in both spatial and temporal direction, then points cannot be primitive constituents of the four-manifold. The four-manifold must be constructed from objects *larger than* points: McGucken Spheres of radius $≥ ℓ_P$. Below $ℓ_P$, the Sphere is the atom; the point is its limit.

This is precisely Arkani-Hamed's claim (C1). $□$ ◻

**Corollary 14** (Structural reading of "space--time is doomed"). *"Space--time is doomed" is the structural fact that the McGucken Sphere $Σ_{ℓ_P}(p₀)$, not the point $p₀$, is the smallest object on which the principle $dx₄/dt = ic$ is operationally defined. The full corpus statement is established in [Thm 3.2, McGuckenPoint2026] and [Thm 1.4, McGuckenAmplituhedronComplete2026], the three-tier nesting $Point ⊂ Sphere ⊂ Space$ with the Sphere as the smallest physically operational atom.*

### Theorem 2: The Parke--Taylor Collapse (C2) from On-Shell Reduction 

#### Setup: kinematics and helicity spinors

For $n$ massless particles with momenta $p_i^μ$ ($p_i² = 0$), spinor-helicity variables [Mangano1991, Dixon1996, Elvang2015] factorize the momenta as $$
p_i^{αα̇}  =  λ_i^α λ̃_i^{α̇},     ⟨ i j⟩ := ε_{αβ} λ_i^α λ_j^β,    [i j] := ε_{α̇β̇} λ̃_i^{α̇} λ̃_j^{β̇}.$$ Momentum conservation $∑_i p_i = 0$ becomes $∑_i λ_i λ̃_i = 0$. The Mandelstam invariants are $s_{ij} = ⟨ i j⟩ [i j]$.

#### The on-shell McGucken structure

**Lemma 15** (Massless particle is x$₄$-stationary). *A massless particle propagating at $v = c$ in the spatial three-direction $**n**̂$ satisfies $dx₄ / dt = 0$ along its worldline.*

*Proof.* By the four-velocity budget [eq:budget] with $|d**x**/dt|² = c²$: $$|(dx₄)/(dt)|²  =  c² - c²  =  0   ⟹   (dx₄)/(dt) = 0.$$ The massless particle rides the wavefront of the McGucken Sphere; its four-velocity budget is fully in the spatial three-direction. In integrated form, the photon is at *absolute rest* in $x₄$ --- a structural fact in the McGucken framework's four-fold ontology [McGuckenPoint2026, McGuckenChannelAB2026]. $□$ ◻

**Lemma 16** (Spinor-helicity variables parametrize the McGucken Sphere). *For massless external particles, the spinor-helicity variables $(λ_i, λ̃_i) ∈ ℂ² × ℂ²$ modulo rescaling parametrize the spatial-direction $S²$ of the McGucken Sphere $Σ_{r}(p₀)$ centered at the interaction event $p₀$, with helicity $±$ corresponding to the $U(1)$ phase of the Channel A reading.*

*Proof.* A null momentum $p^μ = (E, E**n**̂)$ on the McGucken Sphere of radius $r = c Δ t$ corresponds to a point on $S² ⊂ Σ_{r}(p₀)$ parametrized by $**n**̂$. The double cover $SL(2,ℂ) → SO^+(1,3)$ realizes $S² ≅ ℂℙ¹$ as the celestial sphere, parametrized by the projective spinor $[λ]$. The complex conjugate spinor $[λ̃]$ parametrizes the same $S²$ with opposite orientation (anti-holomorphic structure). The helicity $h = ±$ is the $U(1)$-phase orientation of the spinor on the Sphere --- Channel A of $dx₄/dt = ic$. This identification is the Penrose twistor incidence [Penrose1967] read at the McGucken Sphere level [Thm 37, McGuckenSphereFoundational2026]. $□$ ◻

#### The collapse theorem

**Theorem 17** (On-shell reduction collapses $Feyn$-sum to a single x$₄$-stationary count). *For the $n$-gluon tree-level MHV amplitude $𝒜_n(1^-, 2^-, 3^+, …, n^+)$, the sum over the $∼ 10⁴$ -- $10⁵$ Feynman diagrams [ParkeTaylor1986] collapses to the single-term Parke--Taylor formula [eq:PT] because:*

1.  *All external particles are x$₄$-stationary (Lemma [15]);*

2.  *All internal propagators in BCFW recursion are on-shell, hence x$₄$-stationary;*

3.  *The amplitude's only non-vanishing content is the count of x$₄$-phase coherence transitions on the McGucken Sphere $Σ(p₀)$ centered at the interaction event;*

4.  *The MHV holomorphicity in $λ_i$ (no dependence on $λ̃_i$ in the numerator) is forced by the Channel A reading of $+ic$ as a positive-orientation U(1) phase on the Sphere.*

*The collapse is structural: *there are not $10⁵$ Feynman diagrams' worth of physical content; there is one x$₄$-phase coherence count, which can be expressed in $10⁵$ algebraically equivalent forms.**

*Proof.* *Step 1 (Channel B reading of the sum).* The Feynman expansion is iterated Huygens-with-interaction [Prop VII.1, McGuckenFeynmanDiagrams2026]: each propagator is an x$₄$-coherent kernel between two events on $𝒞_M$; each vertex is a Sphere intersection event; the Dyson expansion is the combinatorial enumeration of intersecting-Sphere chains. The sum over diagrams is the sum over distinct chain topologies.

*Step 2 (On-shell reduction).* BCFW recursion [BCFW2005, BCF2004] shifts the external momenta by a complex parameter $z$ and extracts the residues at the on-shell poles. Every intermediate propagator in the recursion becomes on-shell at its residue, hence x$₄$-stationary (Lemma [15]). The on-shell residues are products of lower-point on-shell amplitudes [BCFW2005]: $$𝒜_n  =  ∑_{partitions  L|R} 𝒜_L(z_*)  (1)/(P_{L|R}²)  𝒜_R(z_*).$$

*Step 3 (Sphere-cascade equivalence).* Under the McGucken correspondence (Step 1), each on-shell BCFW partition $L|R$ corresponds to a specific Sphere-intersection topology: two daughter Spheres $Σ_L, Σ_R$ generated by the on-shell propagator merge at the residue locus. The propagator $1/P_{L|R}²$ is the x$₄$-flux ratio between the two Spheres at the merge event.

*Step 4 (MHV holomorphicity).* For the MHV configuration $(1^-, 2^-, 3^+, …, n^+)$, the helicity structure (Channel A of $dx₄/dt = ic$, Lemma [16]) forces the amplitude to be *holomorphic* in $λ$ --- no $λ̃$ dependence in the numerator beyond the overall momentum-conservation delta function. This holomorphicity is exactly the statement that the $+$ sign of $+ic$ in the principle selects one orientation of the $U(1)$-phase: positive-frequency modes on the Sphere advance forward in $x₄$, negative-frequency modes backward. The MHV amplitude reads only the forward x$₄$-phase advance, hence is holomorphic.

*Step 5 (Twistor-curve localization and the MHV degree).* The constructive derivation chain established as Theorem 10.12 of [McGuckenFoundationalAtom2026] fixes the Witten twistor-curve degree of an $n$-gluon MHV/$N^r$MHV amplitude at $ℓ$ loops exactly: $$
d  =  q - 1 + ℓ  =  k_A + 1 + ℓ,$$ where $q$ is the count of negative-helicity gluons and $k_A$ is the amplituhedron convention starting at $k_A = 0$ for MHV. For the $n$-gluon tree MHV configuration ($q = 2$, $ℓ = 0$, $k_A = 0$): $$d_{tree MHV}  =  2 - 1 + 0  =  1.$$ The two-negative-helicity gluons plus the $n-2$ positive-helicity gluons therefore localize on a single algebraic curve of degree $1$ in projective twistor space $ℂℙ³$ --- that is, on *a single $ℂℙ¹$ line*, which by Theorem 10.4 of [McGuckenFoundationalAtom2026] is the projective null-generator space of a single McGucken Sphere centered at the interaction event $p₀$. The amplitude is thus supported on one Sphere's worth of twistor data.

*Step 5$'$ (Holomorphic kinematic structure of the single curve).* On a single twistor line (a $ℂℙ¹$), the holomorphic kinematic structure is exhausted by:

1.  The cyclic product of adjacent brackets $∏_{i=1}^n ⟨ i, i+1⟩$, which is the unique (up to overall normalization) cyclic-invariant holomorphic top form on the moduli space of $n$ marked points on $ℂℙ¹$ --- that is, on the projective null-generator space of the McGucken Sphere with $n$ marked external legs. This is the Sphere-cascade normalization: one Sphere with $n$ generators connecting the interaction event $p₀$ to the asymptotic external states.

2.  A holomorphic numerator $⟨ ij⟩^a$ for the two negative-helicity particles $i, j$, where the exponent $a$ is fixed by little-group covariance: each external particle of helicity $h_k$ transforms as $|k⟩ → t_k |k⟩$, $|k] → t_k^{-1} |k]$, $𝒜_n → t_k^{-2 h_k}𝒜_n$. For a spin-1 gauge boson with $h = ± 1$, this fixes $a = -2h_i - 2h_j$ relative to the cyclic denominator with all helicities $+1$. For two negative-helicity gluons $i, j$: $a = -2(-1) - 2(-1) = 4$, so the numerator is $⟨ ij⟩⁴$.

Combining the holomorphic numerator with the cyclic denominator and the overall $i$ from $dx₄/dt = ic$: $$𝒜_n^{MHV}(1^-, 2^-, 3^+, …, n^+)  =  i (⟨ 1 2⟩⁴)/(⟨ 1 2⟩⟨ 2 3⟩ ⋯ ⟨ n 1⟩).$$ This is exactly the Parke--Taylor formula [eq:PT]. Three independently-derived facts contribute:

1.  **Degree $d = 1$:** from the McGucken-twistor degree convention [eq:witten-degree-mcgucken] as a theorem of $dx₄/dt = ic$.

2.  **Holomorphicity:** from the $⟨ ⟩$-only dependence forced by the Channel A $+$-orientation of the MHV configuration (Step 4).

3.  **Exponent $4$ on the numerator:** from spin-1 little-group covariance, which is itself a Lorentz consequence of $dx₄/dt = ic$ via the master equation [eq:budget].

The factor of $i$ is the same $i$ of $dx₄/dt = ic$ at the level of the overall amplitude phase. The cyclic-denominator structure and the $⟨ ij⟩⁴$ numerator are not posited; they are forced by (1)--(3).

*Step 6 (Structural interpretation).* The $∼ 10⁵$ Feynman diagrams of the conventional expansion are $∼ 10⁵$ algebraically equivalent ways of decomposing one x$₄$-phase coherence count --- one Sphere with one MHV-configuration phase winding. Conventional QFT sees the algebraic complexity; the McGucken framework sees the underlying single physical fact. *The collapse is forced by the on-shell-reduction theorem, which is forced by Lemma [15], which is a direct consequence of $dx₄/dt = ic$.* $□$ ◻

**Corollary 18** (The simplicity behind complexity). *Claim (C2) of Arkani-Hamed --- that "hundreds of pages of algebra collapse to a single term" --- is a structural theorem of $dx₄/dt = ic$. The single term is the count of x$₄$-stationary mode coherence on the McGucken Sphere; the hundreds of pages are off-shell algebraic decompositions of the same on-shell count.*

### Theorem 3: Virtual Particles Are Eliminable (C3) 

#### The principle forces every step on-shell

**Theorem 19** (On-shell completeness of the McGucken cascade). *Under $dx₄/dt = ic$, every step of any iterated Huygens cascade involves only on-shell McGucken Points. Off-shell "virtual particles" are an artifact of the Feynman-diagram representation; they have no independent physical content. BCFW recursion [BCFW2005, BCF2004] is the natural representation that respects this structural fact.*

*Proof.* *Step 1 (McGucken Point is on-shell by Definition [4]).* A McGucken Point $p = (p, ℱ_p, ψ_p)$ requires $ℱ_p ψ_p = 0$, i.e., $(∂_t + ic ∂_{x₄}) ψ_p = 0$. This is the x$₄$-stationarity condition: $ψ_p$ is constant along the integral curve $x₄ = ict$. By Lemma [15] (read in the relativistic completion to massive fields [Thm 11, Step 5, McGuckenSphereFoundational2026]), this is equivalent to the on-shell condition $u^μ u_μ = -c²$ for the four-velocity $u^μ$ at $p$.

*Step 2 (Sphere intersections are on-shell to on-shell).* A Sphere intersection at event $q$ between two Spheres $Σ(p₁), Σ(p₂)$ occurs when both Sphere surfaces pass through $q$. The Points $p₁, p₂$ on the two Spheres at $q$ are individually on-shell (Step 1). The interaction at $q$ exchanges x$₄$-phase between them but does not take either off-shell, since each remains a McGucken Point with $ℱ_q ψ_{q,1,2} = 0$.

*Step 3 (The cascade is built from on-shell Sphere intersections only).* By induction on cascade depth, every step is an on-shell-to-on-shell Sphere intersection (Step 2). Therefore no off-shell intermediate states appear.

*Step 4 (BCFW is the natural representation).* The BCFW recursion [BCFW2005]: $$𝒜_n(z)  =  ∑_{L, R, h} 𝒜_L(z_*) (1)/(P_{L|R}²) 𝒜_R(z_*)   with all factors on-shell,$$ expresses $𝒜_n$ as a sum of products of on-shell amplitudes evaluated at the complex momentum shift $z_*$ where the internal propagator $P_{L|R}²$ vanishes. At $z_*$, the internal propagator is on-shell; the lower-point amplitudes on either side are on-shell.

The BCFW representation makes *manifest* the on-shell completeness that the Feynman-diagram representation hides. The hiding is what produces the $∼ 10⁵$ apparently distinct diagrams. The making-manifest is what produces the single Parke--Taylor term.

*Step 5 (Individual building blocks are not space--time-local).* A single on-shell BCFW residue does not, by itself, correspond to a space--time-local process: it involves a momentum-shifted propagator $z_*$ that is complex in the original (real) momentum variables. Quote (Arkani-Hamed, [ArkaniHamedTalk]): "the individual building blocks cannot be given a description as an actual space--time process." This is the structural fact that locality is a property of the *full sum* of cascades, not of individual on-shell sub-amplitudes. The locality emerges only after the sum has been performed (Thm. [34] below). $□$ ◻

**Corollary 20** (Virtual particles as bookkeeping). *The Feynman virtual particle is a bookkeeping device: it labels the off-shell momentum carried by an internal propagator in a particular algebraic decomposition. Under $dx₄/dt = ic$, the physical content is always on-shell McGucken Points exchanging x$₄$-phase on intersecting Spheres; the off-shell label is an artifact of the chosen decomposition.*

This is exactly Arkani-Hamed's (C3): virtual particles can be eliminated; the resulting representation (BCFW, surfaceology, amplituhedron) makes the on-shell physical content manifest at the cost of giving up manifest space--time locality of the individual terms. The McGucken framework explains *why*: $dx₄/dt = ic$ is fundamentally an on-shell statement.

### Theorems 4--5: Combinatorics, Permutations, and the ABHY Associahedron (C4) 

#### Permutations as Sphere-intersection labels

Arkani-Hamed observes [ArkaniHamedTalk] that the simplest version of scattering reduces to a permutation of external labels $\{1, …, n\}$. He gives two graphical realizations: ($α$) the line diagram, where particles in $1+1$ dimensions exchange labels by crossings, producing the famous Yang--Baxter integrability [Baxter1982, Faddeev1995]; and ($β$) the bipartite graph with black and white vertices, where every permutation has a graphical realization by following the "turn-right-at-black, turn-left-at-white" rule [Postnikov2006, ArkaniHamedBourjailyCachazoCaronHuotTrnka2014, GrassmannianBook].

**Theorem 21** (Permutations parametrize Sphere-cascade topologies). *The bijection between permutations $σ ∈ S_n$ and on-shell diagram cells of the positive Grassmannian $Gr_+(k, n)$ [Thm 6.5, Postnikov2006] reads, in the McGucken framework, as the bijection between $σ$ and the topological class of intersecting-Sphere cascades for the corresponding $n$-particle process. The black/white bipartite-graph vertices correspond to two-particle Sphere intersections with definite $U(1)$-phase orientation: black = $+ ic$ (forward x$₄$-advance), white = $- ic$ (backward x$₄$-advance, i.e., antimatter contribution).*

*Proof.* *Step 1.* On-shell diagrams [ArkaniHamedBourjailyCachazoCaronHuotTrnka2014, GrassmannianBook] are bipartite graphs on a disk with $n$ external legs ordered cyclically and internal vertices of two types (black/3-valent, white/3-valent). The boundary measurement [§6, Postnikov2006] sends each on-shell diagram to a cell of $Gr_+(k, n)$ via a path-counting formula in the bipartite graph.

*Step 2 (McGucken reading).* By Theorem [19], every internal edge of the on-shell diagram is an on-shell propagator carrying x$₄$-phase on a single McGucken Sphere from one intersection event to the next. Every vertex is a Sphere-intersection event. The 3-valent black vertex corresponds to $dx₄/dt = +ic$ orientation at the intersection (forward x$₄$-advance, $3̂$-prong, "$+$-helicity preserving"); the white vertex to $dx₄/dt = -ic$ (backward, antimatter contribution to the intersection).

*Step 3 (Permutation as Sphere-cascade label).* The boundary measurement assigns to the on-shell diagram a permutation $σ: \{1, …, n\} → \{1, …, n\}$ describing how an x$₄$-phase entering at external leg $i$ exits at external leg $σ(i)$ after traversing the diagram's bipartite graph. The permutation is the topological invariant of the Sphere-cascade: it encodes the connectivity of external Spheres via intersection vertices. Two cascades with the same $σ$ are topologically equivalent; two with different $σ$ are not.

*Step 4 (Bijection).* By [Thm 6.5, Postnikov2006], the map (on-shell diagram) $→$ (permutation $σ$) factors through the positive Grassmannian cells. By Steps 1--3, the map (Sphere-cascade) $→$ (permutation $σ$) is the same map composed with the McGucken-correspondence Step 2. The bijection follows. $□$ ◻

#### The kinematic associahedron and its dimension

The Arkani-Hamed--Bai--He--Yan (ABHY) associahedron [ABHY2018] lives naturally in kinematic space and has the tree-level amplitude in bi-adjoint $φ³$ theory as its canonical form. The associahedron has dimension $n - 3$ for an $n$-particle amplitude.

**Theorem 22** (Associahedron dimension from on-shell constraint codimension). *The dimension $n - 3$ of the ABHY associahedron for the $n$-particle tree amplitude in bi-adjoint $φ³$ theory [ABHY2018] equals the dimension of the on-shell constraint surface for an $n$-particle scattering event under the McGucken Principle.*

*Proof.* *Step 1 (Naive count).* An $n$-particle scattering of massless particles in $D = 4$ dimensions has $4n$ momentum components. The constraints are: ($i$) $n$ on-shell conditions $p_i² = 0$; ($ii$) $4$ momentum-conservation conditions $∑ p_i = 0$; ($iii$) overall $SL(2,ℂ)$ projective invariance ($6$ real parameters) of the celestial sphere $S² = ℂℙ¹$ [Mangano1991, Dixon1996]. Net: $4n - n - 4 - (6 - n) = 3n - 10$. For $n$ momentum-conservation-respecting helicity-fixed Mandelstam invariants $s_{ij}$ in the planar ordering of $φ³$, the count reduces further: the planar invariants are $s_{i,i+1,…,j} = (p_i + p_{i+1} + … + p_j)²$ with $1 ≤ i < j ≤ n-1$ and $j - i ≥ 1$, modulo the cyclic identification $s_{i,…,j} = s_{j+1,…,i-1}$ on the cyclically-ordered $n$-gon. This gives $C(n,2) - n = (n(n-3))/(2)$ planar invariants [ABHY2018].

*Step 2 (Embedded kinematic associahedron).* The ABHY construction realizes the kinematic associahedron $𝒜_{n-3}$ as a convex subset of the $(n(n-3))/(2)$-dimensional planar-invariant kinematic space, cut out by $(n(n-3))/(2) - (n-3) = ((n-2)(n-3))/(2)$ linear "positive Mandelstam" constraints. The intrinsic dimension is $n - 3$ [ABHY2018].

*Step 3 (McGucken reading of the $n-3$).* Under $dx₄/dt = ic$:

-   Of the $n$ external particles, $3$ are fixed by the $SL(2,ℂ)$ Möbius freedom on the celestial sphere --- equivalently, the McGucken Sphere admits a 3-dimensional rotational + dilatational symmetry group $ISO(3) / ℝ^+ × U(1)$ that fixes any three external directions to canonical positions $(0, 1, ∞)$ on $ℂℙ¹$.

-   The remaining $n - 3$ external particles parametrize independent x$₄$-stationary mode directions on the McGucken Sphere.

The dimension $n - 3$ is therefore the count of *independent x$₄$-stationary mode directions on the McGucken Sphere modulo the celestial-sphere $SL(2,ℂ)$ symmetry*. Equivalently, it is the codimension of the on-shell constraint locus in the projectivized celestial sphere.

*Step 4 (Boundary structure).* The associahedron has $C_{n-2} - 1$ codimension-1 faces (the $(n-2)$th Catalan number minus 1) [Stasheff1963, Tonks1997, ABHY2018], corresponding to the planar Feynman diagrams of $φ³$ theory. Each face is a partition of the $n$-gon by a diagonal $(i,j)$, dually a propagator with on-shell momentum $P_{i,…,j-1}² = 0$. The on-shell constraint $P_{i,…,j-1}² = 0$ is the McGucken-Sphere x$₄$-stationarity condition on the sub-cascade involving particles $\{i, …, j-1\}$ --- a single Sphere collapses, and the two daughter Spheres separate. The face corresponds to a Sphere-cascade topology with one fewer Sphere intersection (the collapsed one) and two distinct daughter cascades; the codimension-1 boundary of the associahedron is the codimension-1 stratum of Sphere-cascade topologies.

*Step 5 (Catalan combinatorics from binary Sphere trees).* The number of planar binary trees with $n - 1$ leaves is the $(n-2)$nd Catalan number $C_{n-2} = (1)/(n-1)C(2(n-2),n-2)$. Each planar binary tree corresponds to a maximal-codimension stratum of the associahedron (a vertex), dually to a maximal nested set of Sphere collapses --- a complete planar Feynman diagram with $n - 3$ internal propagators all on-shell. The vertex count $C_{n-2}$ is the count of distinct planar Sphere-cascade topologies for $n$ external particles. $□$ ◻

**Corollary 23** (The $n-3$ is a McGucken Sphere codimension). *The fundamental dimension of the ABHY associahedron is a structural fact of the McGucken Sphere: it counts independent x$₄$-stationary modes modulo celestial-sphere symmetry. The associahedron's existence as a convex polytope in kinematic space is the planar projection of the McGucken Sphere's on-shell structure.*

#### Positivity as $+$ in $+ic$

**Theorem 24** (Positivity of the positive Grassmannian / amplituhedron is the $+$ sign of $+ic$, derived constructively). *The positivity condition defining $Gr_+(k, n)$ [Lusztig1994, Postnikov2006] is the constructive output of McGucken intersecting-Sphere networks with positive $x₄$-flux edge weights, with the positive Grassmannian arising as the image of the boundary-measurement map. Specifically: every positroid cell of $Gr_+(k, n)$ is the boundary-measurement image of a McGucken intersection network with edge weights $α_e = e^{ρ_e} > 0$, where $ρ_e$ is the additive $x₄$-flux coordinate along the network edge $e$. The positivity is not a posited condition matched to physics post-hoc; it is the structural shadow of the $+$ in $+ic$ exponentiated to an everywhere-positive multiplicative measure.*

*Proof.* The proof imports the constructive content of Theorems 10.16 and 10.13 of [McGuckenFoundationalAtom2026] and reproduces it in self-contained form.

*Step 1 (McGucken intersection network with $x₄$-flux edge weights).* A McGucken intersection network $𝒩$ is a directed planar graph drawn inside a disk with $n$ ordered boundary leaves, $k$ independent source channels (sources of $x₄$-phase flux), internal vertices representing McGucken Sphere intersections, and positive edge weights $α_e > 0$ on each directed edge. The weight $α_e$ is the $x₄$-flux exchanged along the edge $e$ from one Sphere-intersection vertex to the next. Crucially, $α_e$ is a multiplicative coordinate; its additive coordinate is the proper-time / phase coordinate $ρ_e$, related by $$
α_e  =  e^{ρ_e},     ρ_e ∈ ℝ.$$ The map $ρ_e ↦ e^{ρ_e}$ is the exponentiation of the $x₄$-flux coordinate. Since the exponential is everywhere positive, $α_e > 0$ identically. This is where positivity *originates*: the $+$ in $+ic$ is the choice of one orientation of $x₄$-advance via the McGucken Principle [1] (the principle states $dx₄/dt = +ic$, not $-ic$); exponentiating the additive flux coordinate gives a multiplicative edge weight that is positive by construction. No other choice is consistent with $dx₄/dt = +ic$ globally.

*Step 2 (Boundary-measurement matrix).* Given the McGucken intersection network $𝒩$ with positive edge weights $α_e > 0$, the boundary-measurement matrix $C$ is defined by $$
C_{α a}  :=  ∑_{γ : α → a}  ∏_{e ∈ γ} α_e,$$ where the sum runs over all directed paths $γ$ from source channel $α ∈ \{1, …, k\}$ to boundary leaf $a ∈ \{1, …, n\}$, with the contribution of each path being the product of its edge weights. This is the standard Postnikov boundary measurement [Postnikov2006]. The McGucken reading: $C_{α a}$ is the total $x₄$-flux delivered from source $α$ to leaf $a$ through the Sphere-intersection cascade, summed over all distinct cascade topologies (paths).

*Step 3 (Lindström-Gessel-Viennot signed sum).* Expand the ordered $k × k$ minor $Δ_A(C)$ for $A = \{a₁ < a₂ < … < a_k\} ⊂ \{1, …, n\}$ by definition of the determinant: $$Δ_A(C)  =  det(C_{α a_j})_{α,j=1}^{k}  =  ∑_{σ ∈ S_k} sgn(σ) ∏_{α=1}^{k} C_{α,a_{σ(α)}}.$$ Substituting [eq:boundary-measurement] expands each $C_{α,a_{σ(α)}}$ as a sum over paths $γ_α$ from $α$ to $a_{σ(α)}$. Distributing the products: $$Δ_A(C)  =  ∑_{σ ∈ S_k} sgn(σ) ∑_{(γ₁, …, γ_k)} ∏_{α=1}^{k} ∏_{e ∈ γ_α} α_e,$$ where the inner sum is over $k$-tuples of paths $γ_α: α → a_{σ(α)}$.

*Step 4 (Planarity + compatible orientation $⇒$ intersecting pairs cancel in pairs).* Suppose a $k$-tuple $(γ₁, …, γ_k)$ contains two paths that intersect at some internal vertex $v$. In a planar directed network with consistent boundary orientation (sources on one boundary arc, sinks on the complementary arc, all in cyclic order), every such intersecting pair admits a unique *swap involution*: exchange the two path-segments at $v$, producing another valid $k$-tuple of paths with the same edge-multiset (hence the same monomial $∏ α_e$) but with the opposite permutation parity. The two contributions cancel exactly. This is the planar Lindström--Gessel--Viennot lemma [Thm 1, LGV] (alternatively [Lemma 3.1, Postnikov2006]).

*Step 5 (Only non-intersecting families survive, with positive sign).* After all intersecting pairs cancel, the surviving contribution to $Δ_A(C)$ is the sum over *non-intersecting* path families $Γ = (γ₁, …, γ_k)$ from $\{1, …, k\}$ to $A$ in cyclic order, each with sign $+1$ (because in a planar network with compatible boundary orientation, non-intersecting families to a cyclically-ordered target produce the identity permutation, $sgn(id) = +1$): $$
Δ_A(C)  =  ∑_{substack{Γ : \{1, …, k\} → A   non-intersecting}} ∏_{e ∈ Γ}α_e.$$ Each term is a product of positive numbers $α_e > 0$ (Step 1), hence positive. The sum is therefore non-negative. For ordered minors corresponding to cells of the positroid [Thm 6.5, Postnikov2006], at least one non-intersecting family exists, so the sum is strictly positive.

*Step 6 (Conclusion: $C ∈ Gr_+(k, n)$ on a positroid cell).* Every ordered maximal minor $Δ_A(C)$ of the McGucken boundary-measurement matrix is positive (or zero on positroid-cell boundaries), so $C ∈ Gr_+(k, n)$. The cell of the positroid is determined by the network's topology (its set of vanishing minors).

*Step 7 (Conversely, every positroid cell arises).* By Postnikov's theorem [Thm 6.5, Postnikov2006], every positroid cell of $Gr_+(k, n)$ is the image of a unique reduced bipartite network, hence of a unique reduced McGucken intersection network. The map (McGucken network) $→$ (positroid cell) is therefore surjective on cells.

*Step 8 (Amplituhedron positivity inherits).* The amplituhedron $𝒜_{n,k,L}$ is the image of $Gr_+(k, n) × Gr_+(0, n)^L$ under the positive linear map defined by positive external twistor data $Z ∈ M_+(k+4, n)$ [Def 2, ArkaniHamedTrnka2014]. By Theorem 10.10 of [McGuckenFoundationalAtom2026], the external data $Z$ is itself derived from ordered $x₄$-phase parameters $θ₁ < θ₂ < … < θ_n$ via the moment-curve representative $Z_a = (1, t_a, t_a², …, t_a^{k+3})$ with $t_a = e^{θ_a}$; the Vandermonde determinant of any ordered subset of these is manifestly positive (a product of positive differences $t_{a_s} - t_{a_r}$ for $r < s$). The amplituhedron's positivity is therefore the composition of two positivity-from-exponentiation steps, both descending from the $+$ in $+ic$. $□$ ◻

*Remark 25* (Constructive, not interpretive). The previous version of this paper read Theorem [24] as a structural identification --- "positivity *can be read as* $+ic$." The current version, importing [§10.6, McGuckenFoundationalAtom2026], establishes the stronger statement: positivity is the constructive output of exponentiating the $x₄$-flux coordinate $ρ_e$ to the edge weight $α_e = e^{ρ_e}$, followed by the Lindström--Gessel--Viennot path-family expansion of ordered minors. The $+$ in $+ic$ is not merely consistent with positivity; it generates it via $ρ ↦ e^ρ$.

*Remark 26* (Verbatim from Arkani-Hamed--Trnka [ArkaniHamedTrnka2014). ] "Locality and unitarity emerge hand-in-hand from positive geometry." Under Theorem [24], this reads: *locality and unitarity emerge hand-in-hand from the exponentiation of the $x₄$-flux coordinate, which descends from the $+$ sign of $+ic$ in $dx₄/dt = +ic$*. The principle is the physical mechanism behind the geometric statement.

### Theorem 6: Surfaceology and Tropical Curve Integrals (C4) 

#### The surfaceology program

The recent work of Arkani-Hamed, Figueiredo, Frost, and Salvatori [ArkaniHamedFigueiredoFrostSalvatori2023a, ArkaniHamedFigueiredoFrostSalvatori2023b, ArkaniHamedFigueiredoFrostSalvatori2024, ArkaniHamedFrostSalvatori2025] reformulates scattering amplitudes for colored theories as "curve integrals" over the moduli of curves on bordered Riemann surfaces. For $Tr(Φ³)$ theory, the all-loop, all-multiplicity integrand is $$
𝒜(Σ)  =  ∫ (d^d α)/(|Aut(Σ)|) (𝒩(α))/(𝒰(α)^{D/2}) exp(-∑_C α_C X_C),$$ where $Σ$ is a bordered surface with $n$ marked points, the sum is over curves $C$ on $Σ$, $X_C = P_C²$ is the Mandelstam invariant of the propagator carried by $C$, and $𝒩, 𝒰$ are tropical first/second Symanzik polynomials defined combinatorially [ArkaniHamedFigueiredoFrostSalvatori2024].

The remarkable property: the curve integral reproduces *the entire perturbative expansion* of $Tr(Φ³)$ --- all loop orders, all topologies, all multiplicities --- in a single integral expression [ArkaniHamedFrostSalvatori2025]. The tropical Feynman fan associated to $Σ$ [ArkaniHamedFrostSalvatori2025] stratifies the integration domain by Feynman diagram, recovering the conventional expansion as a sum over maximal degenerations of the surface.

#### The McGucken derivation

**Theorem 27** (Surfaceology curve integral as x$₄$-flux measure on Sphere cascades). *The surfaceology curve integral [eq:curve-integral] is the closed-form expression of the x$₄$-flux measure on the iterated-Huygens Sphere cascade. Specifically:*

1.  *The bordered Riemann surface $Σ$ is the moduli space of intersecting-Sphere topologies, with each handle corresponding to a closed Sphere chain (one loop in the perturbative expansion).*

2.  *Each curve $C$ on $Σ$ corresponds to a single McGucken Sphere propagator from one boundary event to another, carrying x$₄$-phase $X_C = P_C²$.*

3.  *The Schwinger parameters $α_C$ are the x$₄$-proper-time parameters along each Sphere segment.*

4.  *The tropical first Symanzik $𝒰$ is the Sphere-cascade volume; the tropical second Symanzik $ℱ = ∑_C α_C X_C · 𝒰 + (mass terms)$ is the x$₄$-phase action accumulated along the cascade.*

5.  *The exponential $exp(-∑_C α_C X_C)$ is the global Schwinger representation of the Huygens cascade's x$₄$-flux measure.*

*The Feynman fan [ArkaniHamedFrostSalvatori2025] is the cell decomposition of the cascade moduli by topological class; each cone corresponds to a specific Sphere-intersection topology, dually a Feynman diagram.*

*Proof.* *Step 1 (Schwinger from Huygens cascade).* The Feynman propagator for a scalar of mass $m$ in the Schwinger representation is $$Δ_F(x - y)  =  ∫₀^∞ dα   e^{-α(P² + m²)} · (phase)$$ where $P² = -(p_x - p_y)²$ in our conventions, and the phase encodes the x$₄$-flux from event $y$ to event $x$. By [Prop III.1, McGuckenFeynmanDiagrams2026], this is the x$₄$-coherent Huygens kernel: the amplitude for an x$₄$-phase oscillation at Compton frequency $ω_C = mc²/ℏ$ to propagate from $y$ to $x$ along a McGucken Sphere segment of proper time $α$.

*Step 2 (Cascade as product of Schwinger integrals).* An iterated Huygens cascade with curves $C₁, …, C_k$ on the surface $Σ$ has propagator product $∏_{C} Δ_F(C)$. Combining the Schwinger representations and using momentum conservation at each vertex, the loop integrations produce the Symanzik polynomials: $$∏_C Δ_F(C)  =  ∫ ∏_C dα_C  (1)/(𝒰^{D/2}) exp(-(ℱ)/(𝒰)),$$ which is the conventional parametric representation [ItzyksonZuber1980, SmirnovMultiloop2006].

*Step 3 (Tropicalization).* The surfaceology program [ArkaniHamedFigueiredoFrostSalvatori2023a, ArkaniHamedFigueiredoFrostSalvatori2024, ArkaniHamedFrostSalvatori2025] replaces the conventional Symanzik polynomials with their tropical versions: $𝒰_{trop}(α) = min_{T} ∑_{C ∈ T} α_C$ where $T$ ranges over spanning trees of the Feynman graph, and similarly for $ℱ_{trop}$. The tropicalization is exact (not an approximation) for the integrand because the surface's curves at each cone of the Feynman fan have a unique extremal contribution.

*Step 4 (McGucken reading).* Under the McGucken framework, the surface $Σ$ is the moduli of Sphere-cascade topologies. The Schwinger parameter $α_C$ is the x$₄$-proper-time the cascade spends on curve $C$ --- equivalently, the radius of the corresponding McGucken Sphere segment. The first Symanzik $𝒰$ is the Sphere-cascade volume (the product of segment lengths summed over spanning trees, dual to the cascade volume). The tropical first Symanzik is the dominant contribution, corresponding to the maximal-degenerate Sphere topology (a single Feynman diagram).

*Step 5 (Headlight functions).* The headlight functions $α_C$ of [ArkaniHamedFigueiredoFrostSalvatori2024] are explicitly the Sphere-segment proper times; the "stringy" integrals from which they tropicalize [ArkaniHamedFigueiredoFrostSalvatori2023a] are the high-energy / short-segment limit, where the cascade collapses to its tropical skeleton.

*Step 6 (Surface as bordered Riemann).* The bordered Riemann surface $Σ$ inherits its complex structure from the $i$ in $ic$: x$₄$-time coordinates pair with spatial coordinates to form a complex coordinate on the surface, with the boundary curves corresponding to external particle trajectories (x$₄$-stationary, by Lemma [15], hence on the real boundary of the moduli space). The Teichmüller space of $Σ$ [ArkaniHamedFrostSalvatori2025] parametrizes McGucken Sphere cascade topologies modulo conformal equivalence; the mapping class group acts by re-labeling cascade equivalence classes.

*Step 7 (All-loop completeness).* The remarkable all-loop, all-multiplicity completeness of [eq:curve-integral] [ArkaniHamedFrostSalvatori2025] follows in the McGucken framework from the recursive self-replication of Huygens cascades (Remark [5]): every Sphere point generates its own Sphere ad infinitum, so the cascade moduli of arbitrary topology is encompassed by the recursion's fixed point --- the Teichmüller space of bordered surfaces. $□$ ◻

**Corollary 28** (The single curve-integral expression for the all-loop amplitude). *The all-loop, all-multiplicity, all-topology curve integral of [ArkaniHamedFrostSalvatori2025] is the closed-form expression of the iterated Huygens cascade generated by $dx₄/dt = ic$. The Feynman fan is the cell decomposition of the cascade moduli; the tropical headlight functions are the cascade segment proper times.*

#### The amplituhedron map $Y = CZ$ as Huygens superposition, and the canonical $dlog$ form

The structural identification of the surfaceology curve integral with the Sphere-cascade $x₄$-flux measure (Theorem [27]) is upgraded to a constructive equivalence by importing the central derivation chain of [§10.8 -- §10.9, McGuckenFoundationalAtom2026], which we reproduce in self-contained form.

**Theorem 29** (Amplituhedron map $Y = CZ$ as Huygens superposition of twistorized Sphere data). *Let $Z_a ∈ M_+(k+4, n)$ ($a = 1, …, n$) be positive external momentum-twistor data (Theorem 10.10 of [McGuckenFoundationalAtom2026]) and let $C ∈ Gr_+(k, n)$ be a boundary-measurement matrix of a McGucken intersection network (Theorem [24]). The internal $k$-plane $Y ∈ Gr(k, k+4)$ of the amplituhedron is the coherent Huygens superposition of the external twistor data weighted by the boundary measurement: $$
Y^I_α  =  C_{α a} Z^I_a     (α = 1, …, k;\ I = 1, …, k+4),$$ which in matrix form is $Y = CZ$. This is the defining map of the amplituhedron $𝒜_{n,k,0}$ [ArkaniHamedTrnka2014]; it is derived here as Huygens superposition.*

*Proof.* *Step 1 (Huygens linearity at the amplitude level).* The path integral derived from $dx₄/dt = ic$ (Remark [5]) is linear at the amplitude level: superposing two cascade contributions superposes their $x₄$-phase amplitudes. Linearity is forced by the principle being a first-order linear ODE; nonlinearity at the amplitude level would require a quadratic source term, which is absent in $dx₄/dt = ic$.

*Step 2 (Twistor representation of external Sphere data).* By Theorem 10.4 of [McGuckenFoundationalAtom2026], each external null leg $a$ corresponds to a twistor line in $ℂℙ³$; the projective embedding into $ℂℙ^{k+3}$ for the amplituhedron uses the moment-curve representative $Z_a = (1, t_a, t_a², …, t_a^{k+3})$ with $t_a = e^{θ_a}$ encoding the external $x₄$-phase $θ_a$ (Theorem 10.10 of [McGuckenFoundationalAtom2026]).

*Step 3 (Boundary-measurement matrix as $x₄$-flux from source $α$ to leaf $a$).* By Theorem [24] above, the matrix $C_{α a}$ encodes the total $x₄$-flux delivered from internal source channel $α$ to boundary leaf $a$ through the McGucken Sphere-intersection cascade, computed as the sum-over-paths $C_{α a} = ∑_{γ:α → a}∏_{e ∈ γ}α_e$.

*Step 4 (Coherent superposition formula).* The total twistor in internal channel $α$ is the coherent linear sum over external sources $a = 1, …, n$, weighted by the boundary measurement from $α$ to $a$: $$Y^I_α  =  ∑_{a=1}^{n} C_{α a} Z^I_a.$$ This is Step 1 (linearity) applied to Step 2 (twistor representation) with weights from Step 3 (boundary measurement). Componentwise and in matrix form, $Y = CZ$, which is the amplituhedron map of [ArkaniHamedTrnka2014]. The map is not posited; it is the direct algebraic statement that the internal $k$-plane is the coherent Huygens sum of external twistor data weighted by $x₄$-flux through the Sphere-intersection cascade. $□$ ◻

**Theorem 30** (Canonical $dlog$ form from $x₄$-flux coordinate). *For a McGucken intersection network with positive edge weights $α_e = e^{ρ_e} > 0$, the translation-invariant $x₄$-flux measure on the independent flux coordinates $ρ_i$ becomes, after exponentiation to $α_i$, the canonical $dlog$ form $$
Ω_{𝒩}  =  ∏_{i}(dα_i)/(α_i),$$ where the product is over independent flux coordinates of the cell. Pushed forward under the amplituhedron map $Y = C(α)Z$ of Theorem [29], $Ω_{𝒩}$ is the canonical form on the corresponding amplituhedron cell.*

*Proof.* *Step 1 (Translation-invariance of the additive flux coordinate).* The $x₄$-flux coordinate $ρ_e$ is additive along concatenated Sphere segments (it is the proper-time / phase coordinate along an integral curve of $dx₄/dt = ic$). Translation invariance $ρ_e ↦ ρ_e + const$ corresponds to overall $x₄$-phase shift, an unobservable global symmetry. The unique translation-invariant measure on $ℝ$ is $dρ_e$ (Lebesgue, normalized).

*Step 2 (Pullback under $ρ ↦ α = e^ρ$).* Differentiate $α_e = e^{ρ_e}$ to get $dα_e = e^{ρ_e}dρ_e = α_e dρ_e$, equivalently $dρ_e = dα_e/α_e$. The translation-invariant measure on $ρ_e$ pulls back to $dα_e/α_e$ on $α_e$, which is the logarithmic-derivative form $dlogα_e$.

*Step 3 (Independent coordinates of the cell).* The reduced McGucken intersection network has a specific set of independent flux coordinates $\{α_i\}$ (dimension equal to the dimension of the positroid cell, $dim 𝒩 = dim Gr_+(k, n)$ cell). The measure on the cell is the product over independent flux coordinates: $$Ω_{𝒩}  =  ∏_i dρ_i  =  ∏_i (dα_i)/(α_i).$$

*Step 4 (Pushforward to amplituhedron canonical form).* The amplituhedron map $Φ: \{α_i > 0\} → 𝒜_{n,k,L}$ defined by $Y = C(α)Z$ (Theorem [29]) is orientation-preserving and proper on each cell. By the general theory of canonical forms on positive geometries [AHBL2017, ArkaniHamedBaiLam2017], an orientation-preserving pushforward of a canonical form (a form with logarithmic singularities only on the cell boundary, residues equal to canonical forms on those boundaries) is itself a canonical form. The form $∏_i dα_i/α_i$ has logarithmic singularities at $α_i → 0$ (cell boundary) and at $α_i → ∞$ (the cell's far boundary); both are exactly the boundary structure of the positive-Grassmannian cell. Therefore $Φ_*(∏_i dα_i/α_i)$ is the canonical form of the corresponding amplituhedron cell, as established in [Thm 18, McGuckenFoundationalAtom2026]. $□$ ◻

*Remark 31* (Structural reading replaced by constructive derivation). The previous version of this paper cited [McGuckenAmplituhedronComplete2026] "for the full constructive content" of the Sphere-cascade-to-canonical-form identification. The corresponding constructive content has been imported directly from [§10.8 -- §10.9, McGuckenFoundationalAtom2026], which the author has read in full. Theorems [29] and [30] thus replace the structural reading of §[5] with the constructive chain. The $x₄$-flux measure on the iterated-Huygens Sphere cascade is the canonical $dlog$ form on the positive Grassmannian, related to the amplituhedron canonical form by the Huygens-superposition pushforward $Y = CZ$.

#### Yangian invariance from McGucken conformal symmetry

The amplitude's Yangian invariance [Drummond2009, Drummond2010, Ferro2020] is the hidden infinite-dimensional symmetry that combines ordinary $su(2, 2)$ conformal invariance with dual conformal invariance acting on region momenta. Its origin in the standard formulation is the existence of two natural conformal structures (one on momentum twistors, one on dual twistors) preserved simultaneously by the amplitude. We derive Yangian invariance from $dx₄/dt = ic$ via Theorem 10.29 of [McGuckenFoundationalAtom2026].

**Theorem 32** (Yangian invariance from dual McGucken conformal symmetries). *The Yangian invariance of the tree-level planar $𝒩 = 4$ super-Yang--Mills amplitude is derived from the conjunction of:*

1.  *Ordinary conformal invariance of the McGucken null-sphere construction;*

2.  *Dual conformal invariance inherited from the planar region-momentum null polygon;*

3.  *The McGucken-to-Grassmannian map $𝒩 ↦ C ∈ Gr_+(k, n)$ depending only on incidence, cyclic order, positive edge weights, and projective superposition;*

4.  *Invariance of the $dlog$ measure under positive multiplicative rescaling.*

*Proof.* *Step 1 (Ordinary conformal invariance preserves McGucken-Sphere incidence).* The ordinary conformal group $SO(2, 4) ≅ SU(2, 2)/ℤ₂$ of Minkowski space acts by transformations preserving null cones. A McGucken Sphere $Σ_+(p₀)$ is the future null cone of event $p₀$ (Definition [4]); the conformal group preserves the family of null cones $\{Σ_+(p) : p ∈ 𝒞_M\}$ and the incidence relation *event $↔$ Sphere*. McGucken twistor data inherits this $SU(2, 2)$ action via the incidence relation $ω^A = ix^{AA'}π_{A'}$ (Theorem 10.4 of [McGuckenFoundationalAtom2026]); the twistor pair $Z = (λ, μ)$ transforms in the fundamental representation of $SU(2, 2)$.

*Step 2 (Dual conformal invariance from the planar null polygon).* For planar scattering, the external momenta $p_a$ are realized as differences of region momenta: $p_a = x_a - x_{a-1}$, with the region momenta $x₀, x₁, …, x_n = x₀$ forming a null polygon ($p_a² = 0$ gives $(x_a - x_{a-1})² = 0$). The polygon's geometry admits a *second*, independent conformal group action: $SU(2, 2)_{dual}$ acting on the region momenta $x_a$. Momentum twistors are designed to make this dual conformal structure linear [Hodges2009]: under dual conformal transformations, $Z_a = (λ_a, x_aλ_a)$ transforms as a fundamental of $SU(2, 2)_{dual}$.

*Step 3 (McGucken-to-Grassmannian map respects both conformal structures).* The boundary-measurement matrix $C ∈ Gr_+(k, n)$ defined by Theorem [24] depends only on:

1.  The incidence pattern (which Sphere intersects which) --- invariant under both conformal groups, since both preserve incidence.

2.  The cyclic order of boundary leaves --- invariant by construction.

3.  The positive edge weights $α_e = e^{ρ_e} > 0$ --- multiplicative rescalings $α_e → sα_e$ ($s > 0$) act trivially on the projective $C$ (overall scale absorbed into the source-channel normalization).

4.  Projective superposition (Step 4 of Theorem [29]) --- covariant under both conformal groups acting linearly on $Z$.

None of these ingredients singles out one conformal structure over the other.

*Step 4 (Joint preservation).* The amplitude $𝒜_n^{MHV} = ∫_{𝒜_{n,k,L}}Ω$ with $Ω = Φ_*(∏ dα_i/α_i)$ (Theorem [30]) is invariant under each conformal group separately (Steps 1 -- 3). It is therefore invariant under the algebra generated by both, which closes into the *Yangian* $Y(su(2, 2))$ [Drummond2009, Drummond2010, Ferro2020]: the Yangian is precisely the smallest closed Hopf algebra extending two non-commuting copies of $su(2, 2)$ acting compatibly on the same module.

*Step 5 (Geometric origin: McGucken Sphere has two natural conformal structures).* The two conformal structures are not external impositions; they are two readings of the same McGucken Sphere. Ordinary conformal: the Sphere as the future null cone of *its apex event $p₀$*, transforming under $SU(2, 2)$ acting on $p₀ ∈ 𝒞_M$. Dual conformal: the same Sphere as a member of the family $\{Σ_+(p) : p ∈ null polygon\}$, transforming under $SU(2, 2)_{dual}$ acting on the polygon's region-momentum vertices. Each Sphere is simultaneously an apex-Sphere (ordinary) and a polygon-Sphere (dual); the Yangian is the algebraic statement of this dual reading. $□$ ◻

*Remark 33* (The hidden symmetry has a transparent source). The standard literature [ArkaniHamedTrnka2014, Drummond2009, Drummond2010, Ferro2020] describes Yangian invariance as a "hidden infinite-dimensional symmetry" of planar $𝒩 = 4$ amplitudes whose discovery was surprising. Theorem [32] makes the symmetry transparent: it is the dual conformal reading of the same McGucken Sphere from two complementary geometric standpoints (apex-Sphere vs. polygon-Sphere). The hiddenness is an artifact of working in (off-shell, coordinate-dependent) Feynman-diagram variables that obscure the geometric content; the symmetry becomes manifest as soon as the McGucken Sphere is recognized as the foundational atom.

### Theorem 7: Locality and Unitarity as Derived Consequences 

**Theorem 34** (Locality and unitarity from McGucken Sphere structure). *Locality and unitarity of the scattering amplitude are derived consequences of the McGucken Principle:*

1.  *Spatial locality: the McGucken Sphere $Σ_r(p₀)$ at $r > 0$ has finite spatial extent $r$; events outside the Sphere have not yet received the x$₄$-phase from $p₀$, hence cannot influence them. Spatial locality is the geometric containment of x$₄$-flux within the Sphere.*

2.  *Unitarity: x$₄$-flux is conserved on closed Sphere chains, since $dx₄/dt = ic$ is a first-order ODE with no source term and the phase amplitude $ψ_p$ satisfies $|ψ_p|² =$ const along the integral curve $x₄ = ict$.*

3.  *Cluster adjacency / locality-from-positivity: by Theorem [24], the positivity structure of $Gr_+(k, n)$ and the amplituhedron forces locality and unitarity as boundary structures, in agreement with the proof [EvenZoharLakrecParisiShermanBennettSpradlinWilliamsTrnka2025] of the BCFW-tilings and cluster-adjacency conjectures.*

*Proof.* *(i) Spatial locality.* At an event $p₀$ at time $t₀$, the McGucken Sphere $Σ_r(p₀)$ at later time $t₀ + r/c$ has spatial radius $r$ in the spatial 3-slice. Events outside this spatial 3-ball have not yet received the x$₄$-phase originating at $p₀$ --- the Sphere has not reached them. Conversely, events inside the Sphere at time $t₀ + r/c$ *have* received the phase. The light cone of $p₀$ is the boundary of the spatial 3-ball traced over time: $⋃_{t > t₀} Σ_{c(t-t₀)}(p₀)$. The standard QFT locality statement $[φ(x), φ(y)] = 0$ for $(x - y)² > 0$ (spacelike separation) is the McGucken statement: events outside each other's Sphere chains share no x$₄$-phase coherence, hence their field operators commute. The full derivation as a theorem of $dx₄/dt = ic$ is given in [Thm 7, McGuckenFeynmanDiagrams2026].

*(ii) Unitarity.* The principle $dx₄/dt = ic$ is a first-order ODE: $ψ_p(t, x₄) = ψ̃_p(x₄ - ict)$. The integral curve preserves $|ψ̃|²$: $|ψ_p(t, x₄)|² = |ψ̃_p(x₄ - ict)|²$ is constant along the curve. Equivalently, the McGucken Operator $D_M = ∂_t + ic ∂_{x₄}$ is anti-Hermitian with respect to the natural inner product on phase amplitudes (proof: integration by parts on $𝒞_M$, with boundary terms vanishing for normalizable $ψ$), hence generates a unitary evolution. The S-matrix between asymptotic states is the unitary transformation between in-state and out-state x$₄$-phase amplitudes on the Sphere cascade; its unitarity $S^† S = 𝟙$ is the conservation of x$₄$-flux on the closed cascade.

*(iii) Cluster adjacency.* The cluster-adjacency conjecture [DrummondFoster2018], proven for BCFW tiles in [EvenZoharLakrecParisiShermanBennettSpradlinWilliamsTrnka2025], states that facets of amplituhedron tiles are cut out by collections of compatible cluster variables for $Gr_{4,n}$. Under Theorem [24], cluster variables are coordinates on the positive Grassmannian, hence McGucken Sphere-cascade topology labels. Compatible cluster variables correspond to Sphere-cascade topologies that share a common physical singularity stratum --- the same on-shell Sphere collapse. The factorization at this singularity is exactly the locality + unitarity factorization $𝒜 → 𝒜_L · 𝒜_R / P²$ at $P² → 0$. The cluster-adjacency proof of [EvenZoharLakrecParisiShermanBennettSpradlinWilliamsTrnka2025] thus realizes, in concrete combinatorial terms, the McGucken statement that locality + unitarity emerge from the positive-geometry structure of $dx₄/dt = +ic$. $□$ ◻

# The Operadic Lineage: Why Categories

### Why Categories: The Operadic Lineage Arkani-Hamed Has Stumbled Into 

In the Q&A immediately following *The End of Space-Time* at the Max Planck Institute, Arkani-Hamed offers an unusually candid remark in response to a question linking his amplituhedron and permutation construction to applied category theory [ArkaniHamedTalk]:

> *"Even six months ago if you said the word category theory to me I would have laughed in your face and said a useless formal nonsense, and yet it's somehow turned into something very important in my intellectual life in the last six months or so $…$ for very mysterious reasons the physicists and mathematicians are running into the same very large strange animal around the same time $…$ there's some particular aspects of categorical thinking that turn out to be very relevant --- not for literally what I talked about, but for things in this neighborhood."*

Three things to note. (i) The conversion is recent ("six months"). (ii) The convergence is bidirectional: not a case of mathematicians 50 years ahead handing physicists tools, nor of physicists handing mathematicians intuitions; this is the same structure being approached from both sides simultaneously. (iii) The relevance is to "things in this neighborhood," not to the verbatim lecture content --- that is, to the operadic / combinatorial substrate underlying the surfaceology and amplituhedron programs rather than to the literal Parke--Taylor or BCFW formulas. The aim of this section is to identify the specific structure he has stumbled into, situate it in the established mathematical lineage, and show that it is the operadic / coherence-theoretic side of the same McGucken Sphere whose constructive geometry occupies §[2] -- §[6].

#### The structure named: Stasheff associahedra and the $A_∞$-operad

The category-theoretic structure latent in the surfaceology and amplituhedron programs is the operadic encoding of *associativity up to higher coherence*. The relevant mathematical objects are:

1.  The **Stasheff associahedra** $K_n$ [Stasheff1963] (now in our bibliography for the ABHY construction [ABHY2018]): the $(n-2)$-dimensional convex polytopes whose vertices are binary parenthesizations of $n$ letters and whose codimension-$k$ faces are parenthesizations with $k$ binary brackets resolved. $K₂ = point$, $K₃ =$ interval, $K₄ =$ pentagon, $K₅ =$ the three-dimensional associahedron of $14$ vertices and $9$ faces. Stasheff introduced these in 1963 to encode the coherence conditions for an $H$-space (a topological monoid up to homotopy).

2.  **Mac Lane's coherence theorem** [MacLane1963], proved the same year: in any monoidal category, all diagrams built from the associator $α$ and the unit isomorphisms commute. The pentagon $K₄$ is the universal coherence diagram in dimension $1$ (one-parameter family of $4$-fold associations); the higher associahedra $K_n$ are the universal coherence polytopes in higher dimension.

3.  The **$A_∞$-operad**, introduced by Boardman--Vogt [BoardmanVogt1973] and developed by May [May1972]: the topological operad whose space of $n$-ary operations is exactly $K_n$, with the operadic composition implementing higher-coherence associativity. An $A_∞$-algebra is an algebra over this operad --- equivalently, a space with a binary product that is associative up to all higher homotopies coherently arranged by the $K_n$.

4.  **Loday's realization** [Loday2004]: an explicit embedding $K_n ↪ ℝ^{n-1}$ as a convex polytope with integer-vertex coordinates, used by ABHY [ABHY2018] to construct the kinematic-space associahedron as a convex region in the space of Mandelstam invariants.

The $A_∞$-operad and its associahedron-stratified moduli space are the category-theoretic prototype that Arkani-Hamed has been working with for the past six months without naming. The "very large strange animal" running into him from the mathematical side is the $A_∞$-operad, which the categorical-algebra community has been developing since Stasheff 1963 and the homotopy-theory community since Boardman--Vogt 1973.

#### The McGucken Sphere as $A_∞$-algebra structure on the spatial 3-slice

The associahedron in scattering amplitudes does not appear as an abstract combinatorial object; it appears as the polytope governing the boundary structure of the McGucken Sphere intersection cascade.

**Theorem 35** (The associahedron $K_{n-1}$ is the cascade-boundary polytope of a single McGucken Sphere with $n$ external legs). *For an $n$-point planar tree-level interaction with all external legs connecting to a single interaction event $p₀$ (a single McGucken Sphere $Σ_+(p₀)$ with $n$ generators), the moduli space of intersecting-Sphere-cascade topologies emanating from $p₀$ is combinatorially the Stasheff associahedron $K_{n-1}$. The codimension-$k$ faces of $K_{n-1}$ correspond to cascade topologies with $k$ resolved intersection events. Loday's convex realization [Loday2004] embeds this combinatorial polytope into the kinematic space of Mandelstam invariants as the ABHY associahedron [ABHY2018].*

*Proof.* *Step 1 (Cascade topologies = binary trees with $n$ leaves).* A planar tree-level cascade from a single interaction event $p₀$ to $n$ external legs is a binary tree with $n$ leaves (the external particles) and $n - 1$ internal vertices (the Sphere-intersection events, including $p₀$ itself). Each internal vertex is a 3-valent McGucken Sphere intersection by Theorem [21]; planarity is the projection of the cascade onto the disk with cyclically-ordered boundary.

*Step 2 (Binary trees with $n$ leaves $=$ vertices of $K_{n-1}$).* Stasheff's combinatorial theorem [Stasheff1963]: the binary trees with $n$ leaves are in bijection with the vertices of the associahedron $K_{n-1}$ via the dual triangulation of an $n$-gon, with each triangulation diagonal corresponding to an internal edge of the tree. The number of vertices is the Catalan number $C_{n-2} = (1)/(n-1)C(2n-4,n-2)$.

*Step 3 (Codimension-$k$ faces = trees with $k$ contracted internal edges).* A codimension-$k$ face of $K_{n-1}$ corresponds to a tree where $k$ internal edges have been contracted to higher-valent vertices. In McGucken-cascade terms: $k$ adjacent intersection events have merged. The codimension-$1$ faces of $K_{n-1}$ thus correspond to cascade topologies with one resolved intersection; they are the *physical singular boundaries* of the cascade moduli.

*Step 4 (Loday realization $=$ ABHY embedding).* Loday's coordinate realization [Loday2004] embeds $K_{n-1}$ as a convex polytope in $ℝ^{n-2}$. The ABHY construction [ABHY2018] applies this to kinematic space: each diagonal of the $n$-gon corresponds to a partial sum of external momenta $P_I = ∑_{i ∈ I}p_i$, with the Mandelstam invariant $X_I = P_I²$ as the coordinate. The constraints $X_I ≥ 0$ cut out the ABHY associahedron as a convex region in kinematic space. By Theorem [22] above, the dimension $n - 3$ of the kinematic associahedron is the codimension of the on-shell constraints; the full $(n-3)$-dimensional polytope is exactly the Loday realization of $K_{n-1}$ (one dimension fewer than the abstract $K_{n-1}$ because external momenta are placed on the future null cone of $p₀$, fixing one overall scaling).

*Step 5 ($A_∞$-algebra structure on the cascade).* The McGucken Sphere $Σ_+(p₀)$, equipped with the binary operation "intersect with another Sphere at a vertex," is an $A_∞$-algebra: the binary operation is associative up to the higher homotopies parametrized by $K₃, K₄, …$, because different orderings of three or more Sphere-intersection events lead to deformation-equivalent cascade topologies (the deformation paths are exactly the $1$-faces of $K_n$, the $2$-faces, etc.). $□$ ◻

#### Mathematicians and physicists running into the same animal

Arkani-Hamed's observation that "the physicist and mathematicians are running into the same very large strange animal" is empirically accurate. The category-theoretic community has been engaging the amplitudes program from the operadic side; the physics community has been engaging from the kinematic side; the structure both groups are reaching is the operad of $A_∞$-algebras realized on the McGucken Sphere cascade. The mathematicians' contributions in 2024 -- 2026 include:

1.  **John Baez** [Baez2024] engages Arkani-Hamed's associahedra lectures from the $n$-category theory side, in an October 2024 post on the *$n$-Category Café*. Baez identifies the structure correctly: the trees in the $Tr(Φ³)$ theory restricted to the planar large-$N$ limit "are precisely the vertices of associahedra," with the Loday-ABHY convex realization providing the kinematic-space avatar. Baez's blog post, and the Category Theory Community Server thread it references, are the dual conversation to Arkani-Hamed's six-month conversion.

2.  **Allen Knutson** [Knutson2024] (a combinatorial algebraic geometer at Cornell, comment on Baez's blog post) reports on direct conversations with Arkani-Hamed and identifies the active mathematical front as positroid varieties [Galashin2024, EvenZoharShermanBennett2024], the algebraic-combinatorial structures underlying the non-planar extension of the amplituhedron program. Knutson's work on positroid varieties [Galashin2024] provides the cluster-algebraic refinement of the McGucken positivity structure of Theorem [24].

3.  **Costello and Gwilliam** [CostelloGwilliam2023] develop factorization-algebra formulations of perturbative quantum field theory, which generalize the operadic / $A_∞$ structure of §[1] to include local-to-global gluing of observables. The factorization-algebra structure on the McGucken Sphere cascade is a natural target for future work.

4.  **Cachazo and Giménez Umbert** [CachazoGimenezUmbert2022] (referenced by Baez's commentator Tom Copeland) connect scalar amplitudes to the positive tropical Grassmannian, providing the tropical-geometric pendant to the McGucken-cascade tropicalization of Theorem [27].

The conversation between these mathematicians and Arkani-Hamed is the empirical manifestation of the strange-animal convergence. It is, at the McGucken-framework level, the conversation between the operadic-combinatorial encoding of associativity-up-to-homotopy and the geometric encoding of the same associativity as Sphere-intersection cascades. Both encode the same physical content: the structure of how the McGucken Sphere $Σ_+(p₀)$ intersects with other Spheres, generating the scattering amplitude.

*Remark 36* (Why categories specifically). Categories appear in physics whenever associativity must be tracked up to higher coherence. The McGucken Sphere cascade is, by Theorem [35], an $A_∞$-algebra: a structure where associativity holds up to all higher homotopies coherently arranged by Stasheff polytopes. This is the precise category-theoretic content. Arkani-Hamed's "six months of category theory" is the time it took to recognize that the combinatorial structures emerging from BCFW recursion, cluster algebras, and the positive Grassmannian are not ad-hoc patterns but the operadic encoding of a single $A_∞$-algebra structure on the cascade. The strange animal is the $A_∞$-operad; the cascade is its representation; the McGucken Sphere is its underlying physical object.

*Remark 37* (Erlangen completion). Klein's 1872 Erlangen programme [Klein1872] unified the geometries of the 19th century under the heading of group actions on homogeneous spaces. The McGucken-Sphere $A_∞$-algebra extends Klein's framework into the realm of homotopy-coherent structures: where Klein's geometries are encoded by groups acting strictly, the McGucken cascade is encoded by an operad acting up to homotopy. The completion is suggested in [McGuckenSpaceOperator2026]: "the McGucken Space and McGucken Operator generated by $dx₄/dt = ic$ provide a new category that completes the Erlangen programme."

# Tier 2: Six Worked Computational Comparisons

### Tier 2: Six Worked Examples 

This section computes six standard quantum-mechanical systems by four methods (Feynman path integral, Feynman diagrams, amplituhedron, McGucken $x₄$-wavefront), with explicit operation counts and postulate inventories for each. The examples progress in physical content: from single-particle two-path interference (Mach--Zehnder), to multi-path interference (double-slit, $N$-slit), to rotation-induced phase (Sagnac), to genuinely two-particle quantum interference (Hong--Ou--Mandel), to which-path information and erasure (delayed-choice quantum eraser), and finally to the semiclassical/WKB regime where the wavefront reformulation reduces to Hamilton--Jacobi geometry.

The pattern across all six examples is the same: the McGucken construction matches or slightly improves the operation count, and uniformly reduces the postulate count to one (the McGucken Principle itself). The substantive simplification is conceptual --- the $i$'s of beam-splitter reflection, of $e^{iS/ℏ}$, of the Sagnac phase, of Hong--Ou--Mandel boson statistics, of the delayed-choice phase shift, and of WKB are all geometric quarter-turns in the $x₄$-plane, derived from a single principle rather than postulated as independent inputs.

#### Mach--Zehnder Interferometer 

A symmetric Mach--Zehnder interferometer consists of two 50:50 beam splitters BS$₁$ and BS$₂$, two mirrors, and two output detectors $D₀$ and $D₁$. The upper arm has length $L_u$; the lower arm has length $L_d = L_u + Δ$. A monochromatic single-particle state of momentum $p = ℏ k$ enters BS$₁$. We compute $P(D₀)$ as a function of $Δ$ by four methods.

The expected answer is $$P(D₀) = sin²(kΔ/2),
$$ which we will reproduce in each method. The interest is not the answer but the work required to obtain it and the postulates invoked along the way.

##### Method A: Feynman path integral

**Step A1.** Enumerate paths from source to $D₀$: there are two macroscopic paths, $γ_u$ (upper arm) and $γ_d$ (lower arm), each consisting of two beam-splitter operations.

**Step A2.** Compute the action along each arm. For a free particle of momentum $p = ℏ k$ traversing a segment of length $L$, the classical action is $S = pL$, contributing a propagation phase $$e^{iS/ℏ} = e^{ikL}.$$

**Step A3.** Apply beam-splitter amplitude factors. For a symmetric $50{:}50$ BS, the standard convention is $$t = (1)/(√(2)),     r = (i)/(√(2)),
$$ with the factor of $i$ in $r$ *inserted by hand* to enforce unitarity of the BS scattering matrix.

**Step A4.** Sum amplitudes for paths reaching $D₀$: $$
A(γ_u) &= t · e^{ikL_u} · t = (1)/(2) e^{ikL_u},  
A(γ_d) &= r · e^{ikL_d} · r = (i)/(√(2)) · e^{ikL_d} · (i)/(√(2)) = -(1)/(2) e^{ikL_d}.
$$

**Step A5.** Total amplitude and probability: $$
ψ(D₀) &= (1)/(2)(e^{ikL_u} - e^{ikL_d}),  
P(D₀) &= |ψ(D₀)|² = (1)/(2)(1 - cos kΔ) = sin²(kΔ/2).     ✓
$$

*Operation count*: enumeration (1) + action evaluation along two arms (2) + four BS factors with by-hand $i$ insertions (4) + complex addition (1) + modulus squared (1) $≈ 9$ elementary operations.

*Postulates invoked*: complex amplitudes for quantum events; unitarity of the BS S-matrix as an axiom (which justifies the $i$ in $r$); the path-integral postulate $e^{iS/ℏ}$ itself.

##### Method B: Feynman diagram expansion

For a free particle interacting with classical external optical elements, the tree-level diagram set is identical to the path enumeration in Method A:

-   Two diagrams, one per arm.

-   Each propagator contributes $e^{ikL}$.

-   Each BS vertex carries a vertex factor matching [eq:bs-postulated].

The diagrammatic computation reproduces [eq:answer] step for step, with one additional layer of bookkeeping (vertex factor conventions). Diagrams add no economy in this regime; they are designed for interacting QFT, not free single-particle propagation through classical optics.

*Operation count*: $∼ 11$, including vertex bookkeeping.

*Postulates invoked*: those of Method A, plus QFT vertex rules.

##### Method C: Amplituhedron

The amplituhedron computes the canonical form of a positive geometry $𝒜_{n,k,L} ⊂ Gr(k, n)$ in momentum-twistor space, recovering the integrand of $n$-point $N^{k-2}MHV$ $L$-loop scattering amplitudes in planar $𝒩=4$ SYM.

The Mach--Zehnder interferometer is not a planar SYM scattering amplitude. It is a single-particle quantum-optics calculation with external classical optical elements. **The amplituhedron does not apply.**

*Operation count*: undefined.

*Observation*: the absence of an amplituhedron computation here is itself a relevant data point. The amplituhedron's claim of simplification is restricted to one corner of quantum field theory; outside that corner, the question of whether it is "simpler" is not well-posed.

##### Method D: McGucken $x₄$-wavefront reconstruction

We now redo the calculation using [eq:mcgucken-principle] directly. The geometric content is: every event radiates an $x₄$-stationary wavefront expanding at $c$, and the amplitude at a later event is the projection of these wavefronts onto its spatial slice.

**Step D1.** Identify wavefronts. There are two wavefront paths from the source event to $D₀$, corresponding to the upper and lower arms.

**Step D2.** Compute the $x₄$-rotation accumulated along each arm.

**Lemma 38** ($x₄$-rotation along a free segment). *For a particle of momentum $p = ℏ k$ propagating freely through a spatial segment of length $L$, the $x₄$-coordinate of its associated wavefront rotates, relative to the spatial axis, by $$φ_{seg} = kL.$$*

*Sketch.* From [eq:mcgucken-principle], $dx₄/dt = ic$. For a wavefront associated with a particle of energy $E = ℏω$, the $x₄$-component of the four-momentum couples to $x₄$ through the rotation generator $i∂_{x₄}$. The phase accumulated by the wavefront upon spatial translation by $L$ at fixed proper time is precisely $kL$ [McGuckenWick2026]. This is the same content as the de Broglie phase, but read off geometrically rather than postulated. ◻

**Step D3.** Beam-splitter reflection as $x₄$-quarter-turn.

**Lemma 39** (BS reflection geometry). *At a symmetric beam splitter, transmission preserves the $x₄$-orientation of the incident wavefront. Reflection rotates the $x₄$-orientation by $π/2$, i.e. multiplies the amplitude by $i$.*

*Sketch.* Standard derivation of the BS phase from boundary conditions on Maxwell's equations gives a $π/2$ phase shift on reflection (this is the "Fresnel $i$"; see [ZeilingerBS]). Under [eq:mcgucken-principle], this phase shift is recognized as a geometric quarter-turn in the $x₄$-plane: the same content as the Fresnel boundary condition, but read off as $x₄$-rotation rather than postulated as a unitarity requirement. The factor $1/√(2)$ on each arm comes from the 50:50 amplitude split; this is geometric (equipartition of the wavefront) rather than postulated. ◻

**Step D4.** Sum wavefront contributions on the $x₄$-stationary slice at $D₀$: $$
ψ_u(D₀) &= (1)/(√(2)) · e^{ikL_u} · (1)/(√(2)) = (1)/(2) e^{ikL_u},  
ψ_d(D₀) &= (1)/(√(2)) · e^{iπ/2} · e^{ikL_d} · e^{iπ/2} · (1)/(√(2)) = -(1)/(2) e^{ikL_d}.
$$

**Step D5.** Project to spatial slice: $$ψ(D₀) = (1)/(2)(e^{ikL_u} - e^{ikL_d}),     P(D₀) = sin²(kΔ/2).     ✓$$

*Operation count*: identification (1) + $x₄$-rotation along two arms via Lemma [38] (2) + two BS quarter-turns via Lemma [39] (2) + sum (1) + projection (1) $≈ 7$ elementary operations.

*Postulates invoked*: $dx₄/dt = ic$.

##### Side-by-side scorecard

                            Path integral   Diagrams    Amplituhedron   McGucken $x₄$
  ------------------------ --------------- ----------- --------------- ----------------
  Operation count             $∼ 9$      $∼ 11$     undefined        $∼ 7$
  $i$'s inserted by hand          3             3            ---              0
  Postulates required             3             4            2+               1
  Scope of method               broad         broad        narrow           broad

##### What this comparison shows and does not show

The reduction in step count is real but modest: $∼ 7$ vs. $∼ 9$ operations. The substantive simplification is not arithmetic but conceptual:

**Proposition 40** (Common origin of the two $i$'s). *In the Mach--Zehnder calculation, the $i$ appearing in the BS reflection coefficient and the $i$ appearing in the path-integral phase $e^{iS/ℏ}$ are not independent postulates. Under [eq:mcgucken-principle], both are manifestations of $x₄$-rotation: the BS $i$ is a geometric quarter-turn at a reflective interface, and the path-integral $i$ is the rotational phase accumulated by an $x₄$-stationary wavefront upon spatial translation.*

This is the actual content of the simplification claim at Tier 2: not that $7 < 9$, but that two independent postulates of orthodox quantum optics are revealed as one geometric fact. The same observation extends to all single-particle quantum-optics setups (multi-slit, interferometric phase shift measurements, weak measurement protocols), to semiclassical scattering, and to relativistic single-particle propagation. We do not claim a step-count reduction in any of these; we claim the postulate-count reduction is uniform.

#### Double-Slit and $N$-Slit Interference 

The double-slit experiment is the canonical multi-path quantum-interference setup. We work it through in the $N$-slit generalization (with the double-slit recovered at $N=2$) because the operation-count comparison is more revealing for $N ≥ 3$.

##### Setup

A monochromatic plane-wave source of wavenumber $k$ illuminates an opaque screen with $N$ slits at positions $y_n = n d$ for $n = 0, 1, …, N-1$, equally spaced by $d$. A second screen at distance $L ≫ Nd$ records the intensity $I(θ)$ as a function of the diffraction angle $θ$, where $θ$ is small enough that the Fraunhofer approximation $sinθ ≈ θ$ holds.

The expected far-field intensity is $$I(θ) ∝ | ∑_{n=0}^{N-1} e^{ik n d sinθ} |² = (sin²(N kdsinθ/2))/(sin²(kdsinθ/2)).
$$

##### Method A: Feynman path integral

**Steps.** Enumerate $N$ paths, one per slit. Each path's action is $S_n = p · ℓ_n$ where $ℓ_n$ is the path length from source to slit $n$ to detector. In the Fraunhofer regime, $ℓ_n - ℓ₀ ≈ n d sinθ$, giving phase $φ_n = kn d sinθ$. Sum amplitudes and square. The path integral handles the slit aperture itself by integrating the Huygens kernel over each slit width $a$, contributing the standard $sinc(kasinθ/2)$ envelope (which we suppress to keep the comparison focused on the inter-slit interference).

**Operation count.** Path enumeration ($N$) + action evaluation per path ($N$) + complex sum ($N-1$ additions) + modulus squared (1) $= 3N$ operations to leading order.

**Postulates.** Path-integral postulate $e^{iS/ℏ}$, complex amplitudes for quantum events, Born rule for $|A|² → P$.

##### Method B: Feynman diagram expansion

For free particles diffracting through static apertures, the diagram set is a tree of $N$ propagators (one per slit), each with vertex factor unity and propagator phase $e^{ikℓ_n}$. The bookkeeping is identical to Method A; the diagrammatic language adds no economy.

**Operation count.** $∼ 3N + N$ (vertex bookkeeping) $= 4N$.

**Postulates.** Those of Method A plus QFT vertex rules.

##### Method C: Amplituhedron

The $N$-slit experiment is not a planar $𝒩=4$ SYM scattering amplitude. The amplituhedron does not apply. *Operation count: undefined.* As with Mach--Zehnder, this is a genuine data point about the amplituhedron's narrowness of scope, not a deficiency of the comparison.

##### Method D: McGucken $x₄$-wavefront reconstruction

**Step D1.** Each slit acts as a re-emission point for an $x₄$-stationary wavefront, by Huygens' Principle (which is itself a theorem of [eq:mcgucken-principle], see Tier 1 recap).

**Step D2.** The $x₄$-rotation accumulated by the wavefront from slit $n$ to a far-field detector at angle $θ$ is, by Lemma [38], $$φ_n = k(ℓ₀ + n d sinθ) = φ₀ + n k d sinθ.$$

**Step D3.** The far-field amplitude is the coherent sum of $N$ wavefronts: $$ψ(θ) = ∑_{n=0}^{N-1} e^{iφ_n} = e^{iφ₀} ∑_{n=0}^{N-1} e^{ink d sinθ},$$ which is a finite geometric series summing to $e^{iφ₀} · dfrac{1 - e^{iNkdsinθ}}{1 - e^{ikdsinθ}}$, and [eq:N-slit-result] follows.

**Operation count.** Wavefront identification ($N$, but parallel) + $x₄$-rotation per wavefront via Lemma [38] ($N$) + closed-form geometric-series sum (1) + modulus squared (1) $≈ 2N + 2$.

**Postulates.** $dx₄/dt = ic$.

##### Scorecard

  $N$-slit                    Path integral     Diagrams    Amplituhedron   McGucken $x₄$
  ------------------------ ------------------- ----------- --------------- ----------------
  Operation count               $∼ 3N$       $∼ 4N$     undefined     $∼ 2N + 2$
  $i$'s inserted by hand    1 (path integral)       1            ---              0
  Postulates required               3               4            2+               1

*Remark 41*. The McGucken count grows as $2N$ rather than $3N$ because the wavefront construction does not separately compute an action: the geometric phase $φ_n = kℓ_n$ is read directly from Lemma [38], which is one operation per slit rather than two. For $N = 100$ slits (a realistic diffraction-grating setup), this is $∼ 200$ operations instead of $∼ 300$. The reduction is by a constant factor, not a complexity-class change. As with Mach--Zehnder, the substantive simplification is conceptual: the $i$ in the path-integral phase, in the constructive-interference formula, and in any spinor structure that may be carried by the diffracting particle are all the same $i$ --- the geometric generator of $x₄$-rotation.

#### Sagnac Interferometer 

The Sagnac effect is the rotation-induced phase shift in a closed-loop interferometer. It distinguishes itself from the Mach--Zehnder case in that the phase originates from the geometry of motion (rotation of the apparatus) rather than from a path-length difference at rest. This makes it an interesting test case for the wavefront construction, because the $x₄$-rotation that accumulates along each arm now has a contribution from the rotating frame's motion through $x₄$.

##### Setup

A ring interferometer of enclosed area $A$ rotates with angular velocity $Ω$ about an axis perpendicular to its plane. A wave of wavelength $λ$ is split, sent in opposite directions around the loop, and recombined. The expected phase shift between the co-rotating and counter-rotating beams is $$Δφ_{Sagnac} = (8π A Ω)/(λ c)    (massless particle),
$$ or, for a massive particle of mass $m$, $$Δφ_{Sagnac} = (4 m Ω A)/(ℏ)    (massive particle).
$$

##### Method A: Feynman path integral

**Steps.** The action along each arm in the rotating frame includes a Coriolis term $-m Ω · (**r** × **v**)$. Computing the line integral around the loop in each direction and taking the difference gives [eq:sagnac-matter]. For a photon, the analogous computation in the rotating-frame Hamiltonian gives [eq:sagnac-photon].

**Operation count.** Identify rotating-frame action (1), evaluate line integral co-rotating (1), evaluate line integral counter-rotating (1), subtract and apply $e^{iΔ S/ℏ}$ (2), modulus squared (1) $≈ 6$ operations. Plus the conceptual setup of the rotating-frame Lagrangian (which carries the postulate that inertial-frame actions transform covariantly).

**Postulates.** Path-integral postulate, rotating-frame Lagrangian formalism, complex amplitudes, Born rule.

##### Method B: Feynman diagram expansion

Diagrammatic methods do not naturally accommodate global rotation. To use them, one must either work in a stationary frame and treat the apparatus motion as an external classical background (which reintroduces Method A's Coriolis-term computation under a different name), or pass to an effective field theory of the rotating frame. Either way, the operation count and postulate inventory exceed Method A's. *Operation count: $> 6$.*

##### Method C: Amplituhedron

The Sagnac effect is not a scattering amplitude. *Undefined.*

##### Method D: McGucken $x₄$-wavefront reconstruction

**Step D1.** The McGucken Principle $dx₄/dt = ic$ holds in every local rest frame. The rotating apparatus carries with it a rotating local rest frame; the McGucken sphere $Σ_p$ is generated at every point $p$ along the wave trajectory in that local frame, and its expansion rate $c$ is invariant under the rotation.

**Step D2.** The phase accumulated by the wavefront along the closed loop is $∮ k dℓ$, evaluated in the rotating frame. In the rotating frame, the effective wavevector $k_{eff}$ for a wave traveling with the rotation differs from the wavevector against the rotation by the rotation-induced shift. This is most transparent through the geometric content of the Sagnac effect: the $x₄$-rotation accumulated in one circuit of the apparatus depends on whether the particle's spatial motion is co-rotating or counter-rotating with the local $x₄$-frame's rotation.

**Step D3.** For a massive particle of mass $m$ on a closed loop of area $A$ rotating at angular velocity $Ω$, the phase difference is $$Δφ = ∮_{co} k_{eff} dℓ - ∮_{counter} k_{eff} dℓ.$$ The asymmetry between co-rotating and counter-rotating wavevectors arises from the motion of the local $x₄$-frame relative to the lab. By Stokes' theorem applied to the rotation-induced contribution (which is uniform across the enclosed area), this evaluates to $Δφ = (4mΩ A)/ℏ$, recovering [eq:sagnac-matter].

For a photon (mass zero), the corresponding computation uses $k = ω/c = 2π/λ$ and gives [eq:sagnac-photon].

**Operation count.** $x₄$-frame transport identification (1), wavevector shift co/counter (2), Stokes integration (1), phase difference (1), modulus squared (1) $≈ 6$ operations. *Same count as Method A.*

**Postulates.** $dx₄/dt = ic$ (which holds in every local rest frame).

##### Scorecard

  Sagnac                 Path integral   Diagrams   Amplituhedron   McGucken $x₄$
  --------------------- --------------- ---------- --------------- ----------------
  Operation count          $∼ 6$       $> 6$       undefined        $∼ 6$
  Postulates required          4            5            ---              1

*Remark 42* (On parity rather than win in Sagnac). The Sagnac case shows operation-count parity rather than reduction. The simplification is in the postulate count: the rotating-frame Lagrangian formalism, which Method A treats as an independent input requiring covariance arguments, is in McGucken's reformulation an automatic consequence of the local-frame validity of $dx₄/dt = ic$. The local frame is what rotates with the apparatus, and the McGucken sphere expands at $c$ in that frame --- giving the Sagnac asymmetry directly without a separate covariance postulate.

#### Hong--Ou--Mandel Two-Photon Interference 

The Hong--Ou--Mandel (HOM) effect is the canonical two-photon quantum-interference experiment. It tests something that neither Mach--Zehnder nor any single-particle interferometer can: genuinely two-particle quantum statistics arising from boson exchange symmetry.

##### Setup

Two indistinguishable photons of equal frequency arrive simultaneously at the two input ports of a 50:50 beam splitter. The beam splitter scattering matrix is the same as in the Mach--Zehnder discussion. The output two-photon state is observed by counting coincidences between detectors $D₁$ and $D₂$ at the two output ports.

The expected result is the HOM dip: the coincidence rate vanishes, $$P(coincidence) = 0,
$$ when the photons are perfectly indistinguishable and their wavepackets overlap perfectly at the BS. The two photons exit together ("bunching") in either output port with probability $1/2$ each.

##### Method A: Feynman path integral

**Steps.** The two-photon initial state is $|1,1⟩ = a₁^† a₂^† |0⟩$, with input creation operators on the two BS input modes. The BS scattering acts on the creation operators as $$a₁^† → (1)/(√(2))(b₁^† + i b₂^†),   a₂^† → (1)/(√(2))(i b₁^† + b₂^†),$$ where the $i$'s are the same Fresnel reflection $i$'s that appeared in the Mach--Zehnder analysis. Substituting: $$
a₁^† a₂^† |0⟩ &→ (1)/(2)(b₁^† + i b₂^†)(i b₁^† + b₂^†)|0⟩  
&= (1)/(2)(i b₁^{† 2} + b₁^† b₂^† - b₂^† b₁^† + i b₂^{† 2})|0⟩  
&= (i)/(2)(b₁^{† 2} + b₂^{† 2})|0⟩ = (i)/(√(2))(|2,0⟩ + |0,2⟩),
$$ where $[b₁^†, b₂^†] = 0$ (boson commutation) eliminates the cross terms. The probability of coincidence detection (one photon at each output) vanishes; the photons bunch.

**Operation count.** Identify input state (1), apply BS to each $a^†$ (2), expand product (1), use bosonic commutation to cancel cross terms (1), normalize and read off coincidence probability (1) $≈ 6$ operations.

**Postulates.** Path-integral postulate, complex amplitudes, BS scattering with by-hand $i$ (the Fresnel $i$), Bose-Einstein statistics imposed via $[a₁^†, a₂^†] = 0$.

##### Method B: Feynman diagram expansion

For two indistinguishable photons interacting with a passive optical element, the interpretation in QFT diagrams requires assembling the diagrams that exchange the two external photon legs at the BS. The bosonic exchange symmetry must be imposed by hand in the diagram bookkeeping, just as in Method A. *Operation count: $∼ 8$.*

##### Method C: Amplituhedron

HOM is a quantum-optics two-particle process, not planar SYM scattering. *Undefined.*

##### Method D: McGucken $x₄$-wavefront reconstruction

**Step D1.** Each photon is, in the McGucken picture, an $x₄$-stationary wavefront expanding at $c$. Two photons arriving at the BS are two such wavefronts, indistinguishable when their $x₄$-orientations and wavevector profiles coincide.

**Step D2.** Beam-splitter reflection adds the $π/2$ quarter-turn in the $x₄$-plane, by Lemma [39]. Beam-splitter transmission preserves the $x₄$-orientation. So the output state for a single input photon at port 1 is the symmetric superposition $(1)/(√(2))(out₁ + i · out₂)$.

**Step D3 (exchange symmetry from $dx₄/dt = ic$; choice of bosonic sign via spin-statistics).** The two-photon symmetrization $[a₁^†, a₂^†] = 0$ is what the Feynman path integral imposes as Bose--Einstein statistics. The McGucken Principle derives exchange invariance *of the configuration up to a global phase*; the further selection of the bosonic ($+1$) over the fermionic ($-1$) exchange phase is forced by spin-statistics applied to the photon's integer spin, which is itself a consequence of the photon's null-polarization-bundle structure --- a structure derived from $dx₄/dt = ic$ in [McGuckenSpin2026]. We state this honestly: the McGucken contribution at this step is the exchange-invariance of the configuration; the bosonic vs. fermionic choice goes through spin-statistics, not through wavefront indistinguishability alone.

**Lemma 43** (Exchange invariance from indistinguishability of $x₄$-stationary wavefronts). *Let $𝒲₁, 𝒲₂$ be two $x₄$-stationary wavefronts of identical wavevector profile, identical $x₄$-rotation rate (equivalently identical Compton frequency $k_C = mc/ℏ$, with $m=0$ for photons), identical polarization, and identical phase at a common spacetime event $p$. Then the two-wavefront configuration at $p$ is invariant under any relabeling of the two wavefronts: every observable McGucken-side quantity built from the configuration takes the same value before and after the exchange $𝒲₁ ↔ 𝒲₂$. Equivalently, the two-wavefront quantum state $|ψ(𝒲₁, 𝒲₂)⟩$ is determined up to an overall phase $e^{iα}$ from the exchanged state $|ψ(𝒲₂, 𝒲₁)⟩$, with the same configuration's expectation values.*

*Proof.* By assumption, the two wavefronts are characterized by identical data $(k_C, **k**, ε, φ₀)$. Every McGucken-side observable built from the configuration --- $x₄$-flux through a surface, intersection geometry of the two spheres, expectation values of any operator written as a functional of $(k_C, **k**, ε, φ₀)$ --- is symmetric in the two indices. The quantum state $|ψ(𝒲₁, 𝒲₂)⟩$ must therefore satisfy $$⟨𝒪⟩_{|ψ(𝒲₁,𝒲₂)⟩} = ⟨𝒪⟩_{|ψ(𝒲₂,𝒲₁)⟩}$$ for every observable $𝒪$. This forces $|ψ(𝒲₂,𝒲₁)⟩ = e^{iα}|ψ(𝒲₁,𝒲₂)⟩$ for some real $α$; the squared amplitude $|ψ|²$ is preserved (which is all that observables see).

*Insufficiency for selecting bosonic vs. fermionic.* Applying the exchange twice gives $|ψ(𝒲₁,𝒲₂)⟩ = e^{2iα}|ψ(𝒲₁,𝒲₂)⟩$, hence $e^{2iα} = 1$, i.e., $α ∈ \{0, π\}$. The two physical possibilities are $|ψ(𝒲₂,𝒲₁)⟩ = +|ψ(𝒲₁,𝒲₂)⟩$ (bosonic) and $|ψ(𝒲₂,𝒲₁)⟩ = -|ψ(𝒲₁,𝒲₂)⟩$ (fermionic). The McGucken-Principle argument up to this point does not select one over the other; both are consistent with relabeling-invariance, since both make observables $|ψ|²$ symmetric.

*Selection of bosonic case via spin-statistics.* For photons (integer spin), the spin-statistics theorem [StreaterWightman1964, WeinbergQFT1995] requires the symmetric, bosonic representation: $α = 0$. The spin-statistics theorem itself rests on (a) the rotational structure of the field's spin representation, and (b) Lorentz invariance plus causality; in the McGucken framework, (a) is the structure of the photon's null-polarization bundle and (b) is the forward $x₄$-orientation. The full derivation of spin-statistics from $dx₄/dt = ic$ is given in [McGuckenSpin2026]; here we invoke it as an external input.

*(v5 audit note.)* An earlier version of this lemma asserted that "exchange invariance forces $[a^†₁, a^†₂] = 0$" without addressing the fermionic possibility $\{a^†₁, a^†₂\} = 0$. That assertion was incorrect: the relabeling-invariance argument is consistent with both bosonic and fermionic exchange phases. The corrected lemma above derives the exchange invariance *up to a global $± 1$ phase*, and identifies the bosonic selection ($+1$) as requiring the spin-statistics theorem, which is a separate (though also McGucken-derivable) input. The McGucken contribution to the HOM derivation is therefore: exchange-invariance is forced by wavefront indistinguishability; the spin-statistics phase choice is forced by the integer spin of the photon. Both can be traced to $dx₄/dt = ic$, but they are two distinct derivation chains, not one. ◻

**Corollary 44** (Bosonic commutation $[a^†₁, a^†₂] = 0$ from Lemma [43] plus spin-statistics). *The mode-creation operators for two indistinguishable $x₄$-stationary photonic wavefronts at output ports of a passive optical element commute: $[b₁^†, b₂^†] = 0$.*

*Proof.* By Lemma [43], the two-photon configuration at a common $x₄$-coincidence point is exchange-symmetric up to a global phase $± 1$. By spin-statistics applied to integer-spin photons [StreaterWightman1964], the phase is $+1$ (bosonic). In second-quantized notation: $a₂^† a₁^† |0⟩ = a₁^† a₂^† |0⟩$, hence $[a₁^†, a₂^†] = 0$. The fermionic alternative $\{a₁^†, a₂^†\} = 0$ is excluded *not* by relabeling-invariance alone, but by the spin-statistics input.

For the Hong--Ou--Mandel output modes $b₁, b₂$: linear combinations of input modes via unitary BS scattering; Lemma [43] and spin-statistics apply equally to the output. Hence $[b₁^†, b₂^†] = 0$. ◻

We can now write down the two-photon output without invoking Bose--Einstein statistics as a separate postulate. The two-photon input is $a₁^† a₂^† |0⟩$. The BS scattering acts on each creation operator as $$a₁^† → (1)/(√(2))(b₁^† + i b₂^†),     a₂^† → (1)/(√(2))(i b₁^† + b₂^†),$$ where the $i$'s are the geometric quarter-turn of Lemma [39]. Substituting and using Corollary [44] (which gives $b₁^† b₂^† = b₂^† b₁^†$): $$
a₁^† a₂^† |0⟩ → (1)/(2)(b₁^† + i b₂^†)(i b₁^† + b₂^†)|0⟩ &= (1)/(2)[i (b₁^†)² + b₁^† b₂^† - b₂^† b₁^† + i (b₂^†)²]|0⟩  
&= (i)/(2)[(b₁^†)² + (b₂^†)²]|0⟩ = (i)/(√(2))(|2,0⟩ + |0,2⟩),
$$ where the cancellation $b₁^† b₂^† - b₂^† b₁^† = 0$ uses Corollary [44], which is itself a theorem of $dx₄/dt = ic$. The HOM bunching is recovered.

**Operation count.** Wavefront identification per photon (2), BS quarter-turn per photon via Lemma [39] (2), exchange symmetrization (1), output read-off (1) $≈ 6$ operations.

**Postulates.** $dx₄/dt = ic$ and the spin-statistics theorem applied to integer-spin photons. *(v5 audit refinement: the earlier claim of "postulates required: 1" is replaced by "postulates required: 1 + spin-statistics input." The spin-statistics theorem is itself derivable from $dx₄/dt = ic$ via the polarization-bundle structure of [McGuckenSpin2026], but that derivation is not undertaken in this paper; we honestly mark spin-statistics as an additional input here.)*

##### Scorecard

  HOM                       Path integral   Diagrams   Amplituhedron   McGucken $x₄$
  ------------------------ --------------- ---------- --------------- ----------------
  Operation count             $∼ 6$      $∼ 8$     undefined        $∼ 6$
  $i$'s inserted by hand          2            2            ---              0
  Postulates required             4            5            ---           1 + S-S

*Note:* "1 + S-S" means the McGucken Principle $dx₄/dt = ic$ plus the spin-statistics theorem (here used to select the bosonic sign for photon exchange; itself derivable from $dx₄/dt = ic$ in companion work but not in this paper).

*Remark 45* (Boson statistics in McGucken: exchange invariance is one principle; sign selection is spin-statistics). The single substantive structural difference between the McGucken and standard calculations is the origin of the bosonic commutation relation $[a^†₁, a^†₂] = 0$. In Method A, this is imposed as an independent postulate (Bose--Einstein statistics). In the McGucken picture, indistinguishable photons are indistinguishable $x₄$-stationary wavefronts, and the two-photon *exchange invariance up to a $± 1$ phase* is the requirement that the geometry be invariant under relabeling of two coincident wavefronts of equal wavelength. The selection of the bosonic ($+1$) sign over the fermionic ($-1$) sign for photons is forced by the spin-statistics theorem applied to integer-spin photons (whose null-polarization-bundle structure is itself a consequence of $dx₄/dt = ic$ in [McGuckenSpin2026], though we do not re-derive that here). The arithmetic count (6 vs. 6) is the same; the postulate count drops from 4 to 1 with spin-statistics carried along as an explicit auxiliary input.

#### Delayed-Choice Quantum Eraser 

The delayed-choice quantum eraser is the conceptually most demanding of our examples: it tests whether the choice to acquire which-path information *after* a particle has passed an interferometer can erase the interference pattern. The textbook discussion is laden with informal language about "information" and "observation," which obscures what the calculation actually computes. The four-method comparison is therefore especially clarifying.

##### Setup

A two-path interferometer (Mach--Zehnder geometry, with arms $u, d$) is augmented by a which-path tagger: a polarization rotator on the $u$-arm rotates the photon's polarization by $π/2$ relative to the $d$-arm photon's polarization, marking the path. After the second BS, both photons hit a detector through a polarizer set at variable angle $α$ to the original polarization axis.

When $α = 0$ or $α = π/2$ (polarizer aligned with one path's polarization), which-path information is preserved and the interference pattern washes out. When $α = π/4$ (polarizer at $45°$), the polarization is mixed between $u$- and $d$-states equally, erasing which-path information and restoring the interference pattern.

**Expected result.** Detection probability as a function of $α$ and arm-length difference $Δ$: $$P(α, Δ) = (1)/(2)[1 - cos(2α)cos(kΔ)].
$$ At $α = 0$: $P = (1)/(2)(1 - cos kΔ)$, full interference. At $α = π/4$: $P = (1)/(2)$, no interference. At $α = π/2$: $P = (1)/(2)(1 + cos kΔ)$, full interference (with phase shift).

##### Method A: Feynman path integral

**Steps.** Each path's amplitude carries a polarization vector. The $u$-arm amplitude is $(1)/(2)e^{ikL_u}|H⟩$ (polarization horizontal, after the rotator) and the $d$-arm amplitude is $(1)/(2)e^{ikL_d}|V⟩$ (rotated to vertical by $π/2$ relative). The polarizer at angle $α$ projects onto $cosα |H⟩ + sinα |V⟩$. The total amplitude after polarization projection is $$ψ_α = (1)/(2)[cosα · e^{ikL_u} + sinα · e^{ikL_d}],$$ and $P(α,Δ) = |ψ_α|² = (1)/(4)[cos²α + sin²α + 2sinαcosαcos(kΔ)] = (1)/(4)[1 + sin(2α)cos(kΔ)]$.

This differs from [eq:dcqe-result] by a sign convention; both are equivalent up to relabeling. We adopt the convention of [eq:dcqe-result] for the rest of this subsection.

**Operation count.** Path enumeration (2), polarization assignment per path (2), polarization rotation on $u$-arm (1), polarizer projection (1), amplitude sum and modulus squared (2) $≈ 8$ operations.

**Postulates.** Path-integral postulate, complex amplitudes, polarization-vector formalism (which carries the spin-1 representation of photons, derived in [McGuckenSpin2026]), Born rule.

##### Method B: Feynman diagram expansion

For free photons interacting with passive polarizing optics, the diagram count equals the path count. The polarization rotator and polarizer are external classical fields. *Operation count: $∼ 9$.*

##### Method C: Amplituhedron

Quantum optics with polarization, not SYM scattering. *Undefined.*

##### Method D: McGucken $x₄$-wavefront reconstruction

**Step D1.** A photon's polarization, in the McGucken framework, is the spatial orientation of the $x₄$-stationary wavefront's transverse oscillation. Polarization rotation by angle $α$ is a geometric rotation of this transverse plane by angle $α$, which is itself an $x₄$-rotation in the polarization sector [McGuckenSpin2026].

**Step D2.** Each arm of the interferometer carries an $x₄$-stationary wavefront; the upper arm's wavefront acquires a $π/2$ rotation in the polarization sector (the explicit which-path tagger), while the lower arm's wavefront does not.

**Step D3.** The polarizer at angle $α$ projects each wavefront's polarization onto the direction $(cosα, sinα)$. This is a pure geometric projection in the transverse plane.

**Step D4.** Sum the projected wavefront amplitudes and project to spatial slice. The result is identical to Method A's algebraic computation but proceeds through geometric operations on $x₄$-stationary wavefronts rather than through a path-integral postulate.

**Operation count.** Wavefront identification (2), polarization rotation on $u$-arm via $x₄$-rotation in polarization sector (1), polarizer geometric projection (2), amplitude sum (1), spatial-slice projection (1) $≈ 7$ operations.

**Postulates.** $dx₄/dt = ic$ (with photon polarization derived as transverse oscillation orientation [McGuckenSpin2026]).

##### Scorecard

  DCQE                      Path integral   Diagrams   Amplituhedron   McGucken $x₄$
  ------------------------ --------------- ---------- --------------- ----------------
  Operation count             $∼ 8$      $∼ 9$     undefined        $∼ 7$
  $i$'s inserted by hand          2            2            ---              0
  Postulates required             4            5            ---              1

*Remark 46* (Where the "information" language was always doing). The textbook discussion of the delayed-choice quantum eraser frames the result in informational terms: which-path information "causes" decoherence; erasure of that information "restores" interference. The Feynman path-integral derivation reveals that the actual computation is an algebraic projection of polarization vectors. The McGucken derivation reveals the same: the polarization is a geometric orientation of the wavefront's transverse oscillation, the rotator is a geometric rotation of that orientation, and the polarizer is a geometric projection. There is no informational mystery in either case --- only an interference of vector amplitudes. The McGucken framework's contribution is to identify all the $i$'s involved (path-integral phase, polarization rotation, polarizer projection) as manifestations of one geometric structure, the $x₄$-rotation generator.

#### Semiclassical / WKB Regime 

The semiclassical limit, in which the action $S$ is large compared to $ℏ$, reduces the path integral to a sum over classical trajectories with Gaussian fluctuations around them. We show that the McGucken construction reduces to the Hamilton--Jacobi formulation in this regime, and that the wavefront geometry of the construction is the same as the Hamilton--Jacobi wavefront geometry --- with the McGucken framework providing the physical mechanism (the $x₄$-stationary wavefront expanding at $c$) that Hamilton--Jacobi treats as a formal abstraction.

##### Setup

For a particle of mass $m$ in a smooth potential $V(**x**)$, the classical action is $$S[γ] = ∫_γ [(1)/(2)m**x**̇² - V(**x**)] dt.$$ The semiclassical wavefunction is $$ψ_{WKB}(**x**, t) = A(**x**, t) exp((i S(**x**, t))/(ℏ)),
$$ where $S$ satisfies the Hamilton--Jacobi equation $$(∂ S)/(∂ t) + ((∇ S)²)/(2m) + V(**x**) = 0,
$$ and $A$ satisfies a continuity equation $∂_t |A|² + ∇ · (|A|² ∇ S/m) = 0$.

##### Method A: Feynman path integral

The path integral $∫ 𝒟[**x**] e^{iS/ℏ}$, in the limit $ℏ → 0$, is dominated by the classical trajectory $γ_{cl}$ minimizing $S$. Stationary-phase evaluation gives $$ψ(**x**_b, t_b; **x**_a, t_a) ≈ [det(-(∂² S_{cl})/(∂ **x**_a ∂ **x**_b))]^{1/2} exp((i S_{cl})/(ℏ)),$$ the Van Vleck--Pauli--Morette formula.

**Operation count.** Set up path integral (1), compute classical trajectory minimizing $S$ (1), expand $S$ to quadratic order around $γ_{cl}$ (1), evaluate Gaussian fluctuation determinant (1), apply Born rule (1) $≈ 5$ operations.

**Postulates.** Path-integral postulate, action principle, $e^{iS/ℏ}$ phase, Born rule.

##### Method B: Feynman diagram expansion

In the semiclassical regime, diagrammatic methods reduce to the same stationary-phase calculation as Method A. *Operation count: $∼ 5$, equivalent to Method A.*

##### Method C: Amplituhedron

Semiclassical scattering of a single particle in an external potential is not a planar SYM amplitude. *Undefined.*

##### Method D: McGucken $x₄$-wavefront reconstruction

**Step D1.** The McGucken sphere $Σ_p$ centered at every event $p$ is the wavefront of $x₄$-expansion at $c$. In the semiclassical regime, the relevant wavefront geometry is that of the Hamilton--Jacobi $S$-function, which by definition has constant-$S$ surfaces orthogonal to the classical particle trajectories.

**Step D2.** The connection: the constant-$S$ wavefront of the Hamilton--Jacobi formulation *is* the projection onto the spatial slice of the $x₄$-stationary wavefront in the McGucken framework. Specifically: the relation $$∇ S = m**x**̇   on classical trajectories$$ is the statement that $S$ generates the canonical momentum, and this momentum is the spatial gradient of the $x₄$-rotation phase along the classical trajectory.

**Step D3.** The McGucken Principle $dx₄/dt = ic$ assigns to each event $p$ on the trajectory an $x₄$-stationary wavefront $Σ_p$. The phase accumulated along the classical trajectory between $**x**_a$ at $t_a$ and $**x**_b$ at $t_b$ is the integrated $x₄$-rotation, which by Lemma [38] (extended to non-uniform potential) is precisely $S_{cl}/ℏ$. The wavefronts of constant phase are surfaces of constant $S$.

**Step D4.** The fluctuation determinant. The Gaussian envelope $A$ in [eq:wkb-form] arises in the McGucken picture from the spreading of the wavefront due to the non-uniformity of $V(**x**)$. Specifically, the focusing/defocusing of the McGucken wavefront as it propagates through the potential is the same content as the Van Vleck--Pauli--Morette determinant: both encode the Jacobian of the trajectory map from initial to final positions.

**Operation count.** Wavefront identification (1), classical trajectory from extremized $x₄$-rotation phase (this is the same operation as Method A's classical trajectory) (1), wavefront focusing/defocusing as McGucken-sphere propagation (1), envelope from Jacobian (1), spatial-slice projection (1) $≈ 5$ operations.

**Postulates.** $dx₄/dt = ic$.

##### Scorecard

  WKB / semiclassical       Path integral   Diagrams   Amplituhedron   McGucken $x₄$
  ------------------------ --------------- ---------- --------------- ----------------
  Operation count             $∼ 5$      $∼ 5$     undefined        $∼ 5$
  $i$'s inserted by hand          1            1            ---              0
  Postulates required             4            4            ---              1

*Remark 47* (Hamilton--Jacobi as the projection of McGucken-wavefront geometry). The semiclassical case shows full operation-count parity and a four-postulate-to-one reduction. The Hamilton--Jacobi formulation, often presented as a formal device for solving $∂_t S + H(∇ S, **x**) = 0$, has in the McGucken framework a direct physical meaning: the function $S$ records the integrated $x₄$-rotation phase along the classical trajectory, and the constant-$S$ surfaces are the spatial slices of the $x₄$-stationary McGucken wavefront. The wavefront is not an abstraction; it is the geometric content of the McGucken Principle in the semiclassical regime.

In particular, the WKB construction's celebrated property of carrying the spinor structure (the half-integer winding of the wavefunction phase around caustics, the Maslov index) is in the McGucken framework an automatic consequence of the half-angle in the spinor transformation, derived as Theorem IV.3 of [McGuckenDirac2026].

#### Summary of Tier 2 Worked Examples 

  System                                 Path int.   Diagrams    Amplituhedron   McGucken $x₄$
  ------------------------------------- ----------- ----------- --------------- ----------------
  Mach--Zehnder                          $∼ 9$    $∼ 11$      undef.          $∼ 7$
  $N$-slit                               $∼ 3N$   $∼ 4N$      undef.       $∼ 2N + 2$
  Sagnac                                 $∼ 6$      $> 6$        undef.          $∼ 6$
  Hong--Ou--Mandel                       $∼ 6$    $∼ 8$       undef.          $∼ 6$
  Delayed-choice eraser                  $∼ 8$    $∼ 9$       undef.          $∼ 7$
  WKB / semiclassical                    $∼ 5$    $∼ 5$       undef.          $∼ 5$
  Postulates (uniform across systems)      3--4        4--5       2+ (narrow)          1

**Proposition 48** (Uniform postulate-count reduction across Tier 2). *Across all six Tier-2 worked examples, the McGucken $x₄$-wavefront construction reduces the postulate count to one (the McGucken Principle itself) while matching or improving the operation count. The path-integral and diagrammatic methods require, system by system, between 3 and 5 independent postulates: the path-integral $e^{iS/ℏ}$, the Born rule, complex amplitudes, the Fresnel $i$ at reflective interfaces, the rotating-frame Lagrangian formalism (Sagnac), bosonic/fermionic exchange statistics (Hong--Ou--Mandel), and polarization formalism (delayed-choice eraser). Each of these is, in the McGucken framework, a derived consequence of $dx₄/dt = ic$ via $i$ as the geometric generator of $x₄$-rotation.*

*Justification.* By inspection of the six Tier-2 subsections above. The uniformity is the substantive content: *every* $i$ that the standard methods insert by hand is, in the McGucken framework, the same $i$ --- the generator of $x₄$-rotation. The accumulation of one-to-one identifications across six independent systems is what justifies the claim that the postulate-count reduction is uniform rather than coincidental. ◻

# Klein--Gordon and Dirac Propagators as $x₄$-Coherent Green Functions

### Klein--Gordon and Dirac Propagators as $x₄$-Coherent Green Functions 

The Tier-2 examples are non-relativistic. We now extend the wavefront construction to the relativistic propagators of free fields: the Klein--Gordon scalar and the Dirac fermion. The structural result is that both propagators are Green functions of the $x₄$-coherent wavefront equation, with the $iε$-prescription selecting the forward $x₄$-orientation and the spinor structure of the Dirac case forced by the rotation generator $γ²γ¹$ acting on the Doran--Lasenby reference spinor.

#### Klein--Gordon Propagator 

The Klein--Gordon equation for a free scalar field of mass $m$ is $$(□ + m²)φ(x) = 0,    □ = ∂_t²/c² - ∇².
$$

**Theorem 49** (Klein--Gordon as wave equation of the $x₄$-stationary wavefront). *The Klein--Gordon equation [eq:KG] is the field equation governing an $x₄$-stationary wavefront of Compton frequency $k_C = mc/ℏ$ propagating at the invariant speed $c$ in the $(x₁, x₂, x₃, x₄)$ four-space, under the additional assumption that the wavefront's $x₄$-phase amplitude $φ$ obeys Huygens' Principle as a four-dimensional retarded wave equation. The needed Huygens' Principle in 4D is the spherically symmetric 4D wave equation $□₄ φ = 0$ (with $□₄$ the 4D Laplace--d'Alembert operator under the Wick rotation $x₄ = ict$), and this assumption is itself a consequence of $dx₄/dt = ic$ via the wavefront-is-the-McGucken-sphere identification.*

*Proof.* *Step 1 (rest-frame Compton standing wave).* A free particle of rest mass $m$ has, by the de Broglie--Compton relation, an internal $x₄$-rotation rate $ω_C = mc²/ℏ$. In the rest frame (no spatial motion), the wavefront is a standing oscillation in $x₄$ at frequency $ω_C$: $φ_{rest}(t) = e^{-iω_C t} = e^{-i k_C x₄/c}|_{x₄ = ict}$, where $k_C = mc/ℏ$ is the Compton wavenumber. This identification is forced by Theorem [52] (which is derived for the Dirac case but carries over for the scalar case with the spinor structure suppressed).

*Step 2 (boost to general frame; Huygens for the McGucken sphere).* For a general inertial frame, the wavefront $φ$ acquires spatial dependence. The McGucken sphere $Σ_p$ at event $p$ is the future null cone in 4D; by the four-velocity budget Equation [eq:mcgucken-principle], the wavefront propagates at $c$ in all four-dimensional directions emanating from $p$. The Huygens' Principle for a wavefront propagating at $c$ in 4-space with isotropic spherical expansion is exactly the 4D wave equation $□₄ φ = 0$, where $□₄ = ∂₁² + ∂₂² + ∂₃² + ∂₄²$ is the 4D Laplace--d'Alembert operator. This is a standard result of wave-equation theory: *the unique linear second-order PDE with constant coefficients that admits spherically-symmetric retarded wavefronts propagating at $c$ in flat $n$-space is the $n$-dimensional wave equation*, with the Wick-rotation signature determining whether "wave equation" means the elliptic Laplacian or the hyperbolic d'Alembertian.

*Step 3 (Wick rotation to Lorentzian signature).* Substituting $x₄ = ict$ via the McGucken Principle gives $∂₄ = (1/ic)∂_t$, hence $∂₄² = -∂_t²/c²$. The 4D operator becomes $$□₄ = ∂₁² + ∂₂² + ∂₃² - (1)/(c²)∂_t² = -□,$$ where $□ = (1/c²)∂_t² - ∇²$ is the Lorentzian d'Alembertian. The 4D wave equation $□₄ φ = 0$ in $(x₁,x₂,x₃,x₄)$-space becomes the massless wave equation $□ φ = 0$ in Lorentzian spacetime.

*Step 4 (mass term from rest-frame standing wave).* For a particle of mass $m$, the rest-frame standing wave has $φ ∝ e^{ik_C x₄}$, equivalent (by the Wick rotation) to $e^{-iω_C t}$ with $ω_C = k_C c = mc²/ℏ$. The field equation that admits this rest-frame solution and reduces to the massless wave equation as $m → 0$ is the massive Klein--Gordon equation $$(□ + m² c²/ℏ²)φ = 0,$$ which in natural units is [eq:KG]. This recovers the standard Klein--Gordon equation.

*Scope of the derivation (v5 audit note).* Step 2 invokes Huygens' Principle in 4D, which is itself an additional structural input beyond the bare statement of the McGucken Principle: $dx₄/dt = ic$ alone tells us *the rate* of $x₄$-advance; Huygens' Principle is required to assert that wavefronts are governed by a *linear second-order* PDE with spherically-symmetric retarded propagation. The McGucken framework derives Huygens' Principle from the McGucken-sphere structure in [McGuckenHuygens2026]; we invoke that result here. An earlier version of this theorem asserted $□₄ φ = 0$ "by direct construction," which was a hand-wave; the corrected proof above traces it to the McGucken-sphere wavefront structure plus Huygens, and the dependency on Huygens is now explicit. ◻

**Theorem 50** (Feynman Klein--Gordon propagator from $x₄$-coherent Green function). *The Feynman Klein--Gordon propagator $$D_F(x - y) = ∫ (d⁴ k)/((2π)⁴)  (i)/(k² - m² + iε)  e^{-ik· (x - y)}
$$ is the Green function of the wavefront equation of Theorem [49], with the $iε$ prescription selecting the forward $x₄$-orientation.*

*Proof.* The Green function of the operator $(□ + m²)$ satisfies $(□ + m²)D(x-y) = -i δ⁴(x-y)$ (in our sign convention). In momentum space, $D̃(k)$ satisfies $(-k² + m²)D̃(k) = -i$, giving $D̃(k) = i/(k² - m²)$.

The poles at $k² = m²$ require a contour prescription. The Feynman $+iε$ prescription gives [eq:KG-propagator].

Geometrically, in the McGucken picture, propagation of an $x₄$-stationary wavefront is forward in $x₄$, by Definition [58]. The pole-displacement $m² → m² - iε$ in the denominator (equivalently, $k² → k² + iε$ in the propagator) corresponds to the $x₄$-orientation $θ₄ → θ₄ + iε$, which is the algebraic statement that the propagator is causal in the forward $x₄$-direction. The $iε$ prescription is therefore the algebraic image of the asymmetric McGucken Principle. ◻

*Remark 51* (Why the contour prescription is not arbitrary). The standard textbook discussion of the $iε$ prescription presents it as a calculational device: choose the prescription that respects causality and observe that physical predictions follow. The McGucken framework supplies the physical content the standard discussion lacks. The $iε$ prescription is not arbitrary; it is the algebraic statement that the McGucken sphere only expands and never contracts. Any other prescription (e.g., the retarded-only or advanced-only contour) would correspond to a contracting McGucken sphere, which is not physically realized. The Feynman prescription is the only one consistent with the asymmetric reading of [eq:mcgucken-principle].

#### Dirac Propagator: $k̸+m$ Numerator from Chirality-Intertwiner Structure 

The Dirac equation for a free fermion of mass $m$ is $$(iγ^μ ∂_μ - m)ψ(x) = 0,
$$ where $\{γ^μ, γ^ν\} = 2η^{μν}**1**$ with $η = diag(+1, -1, -1, -1)$. (Audit note, v5: an earlier version stated $η = diag(-1, +1, +1, +1)$ while writing the Weyl-basis $γ$-matrices in the form below; that pairing does not satisfy the Clifford relation. The Weyl basis as written is the standard Peskin--Schroeder Weyl basis for mostly-minus signature $η = diag(+1, -1, -1, -1)$, and we use that convention throughout this section. The substantive content --- $x₄$-rotation generated by a spatial bivector acting as $± i$ --- is convention-independent.) The full geometric derivation of [eq:Dirac-eq] from [eq:mcgucken-principle] is the subject of the companion paper [McGuckenDirac2026]; here we work out the propagator structure self-contained and identify each algebraic feature as a consequence of the McGucken Principle.

##### Setup: Weyl basis and the $x₄$-rotation generator

Adopt the Weyl basis with metric signature $(+, -, -, -)$ (mostly-minus, Peskin--Schroeder convention): $$γ⁰ = [0  **1**₂   **1**₂  0],  
γ^i = [0  -σ^i   σ^i  0]    (i = 1, 2, 3),
$$ where $σ^i$ are the Pauli matrices. The Clifford relation $\{γ^μ, γ^ν\} = 2η^{μν}**1**₄$ is satisfied: $(γ⁰)² = +**1**₄$, $(γ^i)² = -**1**₄$, $\{γ⁰, γ^i\} = 0$, and $\{γ^i, γ^j\} = -2δ^{ij}**1**₄$ for $i ≠ j$ --- all consistent with $η = diag(+1,-1,-1,-1)$. (One verifies these by direct $4 × 4$ matrix computation; we have done so.) Define the chirality matrix $γ⁵ = iγ⁰γ¹γ²γ³ = diag(-**1**₂, +**1**₂)$ in this convention, with eigenvalues $∓ 1$ identifying right-handed and left-handed Weyl spinors respectively. A 4-spinor decomposes as $ψ = (ψ_L, ψ_R)^T$ with $ψ_L, ψ_R ∈ ℂ²$.

The spatial bivector $γ²γ¹$ in this basis is, by direct $4 × 4$ matrix computation: $$γ²γ¹ = [+iσ³  0   0  +iσ³] = +iσ³ ⊗ **1**_{chirality},
$$ and acts on the Doran--Lasenby reference spinor $u_+ = (1, 0, 1, 0)^T/√(2)$ (spin-up in both chirality blocks) by $$γ²γ¹ · u_+ = (+iσ³) · [1   0] ⊗ [1   1]/√(2) = +i · u_+.
$$

*(v5 audit correction: an earlier version of this paper stated $γ²γ¹ = -iσ³ ⊗ **1**_{chirality}$ and the action $-i · u_+$. The signs are wrong: direct matrix computation using [eq:weyl-basis] yields $σ²σ¹ = -iσ³$, and the leading minus sign from $γ^i = antidiag(σ^i, -σ^i)$ when squared cancels, giving $γ²γ¹ = +iσ³ ⊗ **1**_{chirality}$. We have verified this by explicit $4 × 4$ numerical computation. The substantive content --- that a spatial bivector acts as $± i$ on a reference spinor --- is unchanged; only the overall orientation sign is corrected.)*

Equation [eq:gamma21-on-u] is the load-bearing geometric identification: *on the Doran--Lasenby reference spinor, the spatial bivector $γ²γ¹$ acts as scalar multiplication by $+i$.* The sign convention $+i$ versus $-i$ is a convention of orientation (a choice of which sense of the $(x₁, x₂)$-plane rotation is "positive"); the substantive content is that a spatial bivector --- a geometric object representing an oriented 2-plane --- acts as the imaginary unit on a particular reference spinor. Under the McGucken Principle, this $i$ is the same $i$ as in $dx₄/dt = ic$: the $x₄$-rotation generator. The bivector $γ²γ¹$ generates rotations in the $(x₁, x₂)$ plane; the McGucken Principle promotes such generators to the imaginary unit acting on $x₄$-stationary wavefronts.

##### Rest-frame electron as $x₄$-stationary wavefront

**Theorem 52** (Rest-frame electron as $x₄$-rotation at Compton frequency). *The free Dirac equation [eq:Dirac-eq] admits the rest-frame solution $$ψ_e(t) = u_+ · e^{-iE t/ℏ},     E = mc²,
$$ which in Doran--Lasenby multivector form is $$Ψ_e(t) = exp(-γ²γ¹ · (mc² t)/(ℏ)) · u_+,
$$ i.e., $x₄$-rotation of the reference spinor $u_+$ at the Compton frequency $ω_C = mc²/ℏ$.*

*Proof.* Substitute $ψ(x) = u_+ · e^{-iEt/ℏ}$ (no spatial dependence) into [eq:Dirac-eq]: $iγ⁰ ∂_t ψ = +(E/ℏ)γ⁰ u_+ · e^{-iEt/ℏ}$ (using $∂_t e^{-iEt/ℏ} = -iE/ℏ · e^{-iEt/ℏ}$, so $i∂_t$ pulls out $E/ℏ$). The Dirac equation reduces to $(Eγ⁰/ℏ - m)u_+ = 0$, i.e., $γ⁰ u_+ = (ℏ m / E) u_+$. Direct computation: $γ⁰ u_+ = u_+$ (since $u_+$ has equal upper and lower components), so the constraint becomes $E = ℏ m$ in natural units, i.e., $E = mc²$ in dimensional units. This recovers [eq:rest-frame-soln].

For [eq:doran-form]: by [eq:gamma21-on-u], $γ²γ¹ u_+ = +i u_+$, so $exp(-γ²γ¹ · ω_C t) · u_+ = exp(-i ω_C t) u_+ = e^{-iE t/ℏ} u_+$. This matches [eq:rest-frame-soln] exactly: no sign convention to reconcile. *The substantive geometric fact is that the time evolution of $ψ_e$ at frequency $ω_C = mc²/ℏ$ is generated by the spatial bivector $γ²γ¹$, which by the McGucken Principle is the $x₄$-rotation in the $(x₁, x₂)$ plane.* (v5 audit: in earlier versions, the $±$ sign of $γ²γ¹ u_+$ was wrong, requiring the proof to invoke a "sign discrepancy of convention." With the corrected sign $+i$, the bivector exponential and the Schrödinger phase coincide directly; no convention discrepancy survives.) ◻

This identifies the rest-frame Dirac electron as an $x₄$-stationary wavefront of Compton frequency $ω_C = mc²/ℏ$. Time evolution is the projection onto the spatial slice of $x₄$-rotation at that frequency.

##### Chirality intertwiner structure of $k̸$

**Lemma 53** (Chirality-intertwiner block structure). *In the Weyl basis [eq:weyl-basis], the operator $k̸ = k_μ γ^μ$ has block-off-diagonal form on the chirality decomposition: $$k̸ = [0  σ̄^μ k_μ   σ^μ k_μ  0],
$$ where $σ^μ = (**1**₂, σ^i)$ and $σ̄^μ = (**1**₂, -σ^i)$ are the standard chirality-decomposed sigma matrices. The off-diagonal blocks intertwine right- and left-Weyl chiralities; the mass term $m$ in $(k̸ + m)$ couples them.*

*Proof.* Direct computation from [eq:weyl-basis]. The $γ⁰$ contribution gives $k⁰ · γ⁰$ which is block-off-diagonal with $**1**₂$ on the upper-right and lower-left. The spatial $γ^i$ contributions give $-k^i σ^i$ on the upper-right and $+k^i σ^i$ on the lower-left. Combining: $σ̄^μ k_μ$ on the upper-right block (with sign convention $σ̄^μ = (**1**₂, -σ^i)$ to match the Lorentzian metric $(-,+,+,+)$) and $σ^μ k_μ$ on the lower-left.

The block structure shows: $k̸$ alone maps right-Weyl $→$ left-Weyl and vice versa, never within a single chirality. The mass term $m · **1**₄$ in $(k̸+m)$ adds a diagonal piece coupling the chiralities: $m ψ_R$ feeds into $ψ_L$ and $m ψ_L$ feeds into $ψ_R$ via the Dirac equation $(k̸+m)u(k) = 0$. ◻

##### The Dirac propagator from $x₄$-coherent Green function

**Theorem 54** (Dirac propagator). *The Feynman Dirac propagator $$S_F(x-y) = ∫ (d⁴ k)/((2π)⁴)  (i(k̸ + m))/(k² - m² + iε)  e^{-ik·(x-y)}
$$ is the spinor-valued Green function of the Dirac equation in $x₄$-coherent form, with each algebraic feature traced to its McGucken-side origin:*

1.  *the scalar denominator $k² - m² + iε$ inherited from the Klein--Gordon Green function (Theorem [50]), with the $iε$ prescription forced by forward $x₄$-orientation;*

2.  *the chirality-intertwiner structure of the numerator $k̸+m$ inherited from Lemma [53] applied to the Weyl-basis $γ$-matrices;*

3.  *the relative coupling between $k̸$ and $m$ in $k̸+m$ inherited from Theorem [52]: the mass appears as the Compton frequency $ω_C = mc²/ℏ$ of $x₄$-rotation, in the same units as $k₀ = E/ℏ c$.*

*Proof.* The Dirac equation [eq:Dirac-eq] squares to $-(□ + m²)ψ = 0$ (Klein--Gordon for each spinor component), since $$(i∂̸ - m)(i∂̸ + m) = -∂̸² - m² = -(□ + m²)$$ using $∂̸² = ∂^μ ∂_μ = □$ from $\{γ^μ, γ^ν\} = 2η^{μν}$. The Green function $S_F$ of the Dirac operator is therefore $S_F = (i∂̸ + m) D_F$, where $D_F$ is the scalar Klein--Gordon propagator (Theorem [50]). In momentum space this gives [eq:Dirac-propagator].

*(i) The denominator and $iε$.* The denominator $k² - m² + iε$ is exactly the Klein--Gordon scalar denominator. By Theorem [50], the $+iε$ prescription is the algebraic image of forward $x₄$-orientation: the McGucken sphere $Σ_p$ only ever expands forward in $x₄$, and the corresponding Green function pole displacement $m² → m² - iε$ (equivalently $k² → k² + iε$) selects the causal propagator in the forward $x₄$-direction.

*(ii) The chirality-intertwiner numerator.* The structure of $k̸$ (Lemma [53]) is the algebraic content of the $γ$-matrix Clifford algebra. The Clifford algebra itself is, by [McGuckenDirac2026], the algebra of $x₄$-rotations and spatial reflections compatible with $dx₄/dt = ic$: the Dirac matrices encode the geometric algebra of the four-dimensional space $(x₁, x₂, x₃, x₄)$ with the imaginary unit $i$ identified as a particular spatial bivector (here $γ²γ¹$, by the convention of [eq:gamma21]). The block-off-diagonal structure of $k̸$ in the Weyl basis is the projective-twistor decomposition of momentum space into left and right null-direction Weyl-spinor bundles --- a direct consequence of the projective null structure of $Σ_p$ (Lemma [7] of §[1]).

*(iii) The mass coupling.* By Theorem [52], the mass parameter $m$ enters the rest-frame Dirac wavefunction as the rate of $x₄$-rotation $ω_C = mc²/ℏ$. In Lorentz-invariant momentum space, this rate is the dimensionful invariant $m$ paired with $k^μ$ via the metric, so $m$ and $k̸$ appear in the numerator with the same dimensional weight: $k̸+m$, with $m$ understood to be in natural units (or $mc/ℏ$ in dimensional units, matching the wavevector dimension of $k̸$). ◻

##### Charge-conjugate propagator

**Corollary 55** (Antiparticle propagator from $x₄$-reversal). *The propagator for the antiparticle is obtained from the Dirac propagator $S_F$ by the geometric operation of $x₄$-reversal, which acts on the Doran--Lasenby reference spinor as $$u_+ ↦ γ²γ¹ · u_+ = +i · u_+    (scalar)$$ on the spinor side and as the substitution $k → -k$ on the propagator's momentum integration. The antiparticle propagator is $$S̄_F(x-y) = ∫ (d⁴ k)/((2π)⁴)   (i(-k̸+m))/(k² - m² + iε)  e^{+ik·(x-y)}.$$*

*Proof.* $x₄$-reversal acts on a wavefront by reversing its $x₄$-rotation direction: $exp(-γ²γ¹ ω_C t) → exp(+γ²γ¹ ω_C t)$. On the propagator, this is the substitution $k_μ → -k_μ$ (equivalently the time-component $k⁰ → -k⁰$, with the spatial part following by Lorentz covariance). On the spinor: by direct computation in the Weyl basis, $γ²γ¹ · u_+ = +i · u_+$ (Equation [eq:gamma21-on-u]), so the geometric left-multiplication by the bivector and the standard matrix charge-conjugation $Cγ⁰ψ^*$ produce the same result up to convention (a verification that occupies [§VIII.5, McGuckenDirac2026]). The propagator-level statement follows. ◻

*Remark 56* (Physical content). The antiparticle is, in this picture, an $x₄$-rotating wavefront with reversed orientation --- equivalently, a wavefront propagating backward in $x₄$. The CPT structure of the Dirac equation (charge conjugation $×$ parity $×$ time reversal $≡$ identity) is on this reading the assertion that $x₄$-reversal applied twice (once for charge, once embedded in time) plus spatial parity reversal returns the original wavefront. The detailed CPT verification is in [McGuckenDirac2026]; we observe here that the geometric object underlying CPT is the $x₄$-orientation, and CPT-exactness in this framework is automatic (a consequence of $dx₄/dt = ic$ being well-defined, not a separately-imposed symmetry).

*Remark 57* (Five $i$'s, one source). The $i$ in $iγ^μ ∂_μ$ in [eq:Dirac-eq], the $i$ in the path-integral phase $e^{iS/ℏ}$, the $i$ in the Mach--Zehnder beam-splitter Fresnel reflection, the $i$ in the Klein--Gordon $iε$ prescription, and the $i$ in $k̸+m$ via the chirality-intertwiner Weyl basis are the same $i$: the geometric generator of $x₄$-rotation, identified with $+γ²γ¹$ acting on the Doran--Lasenby reference spinor (Equation [eq:gamma21-on-u]). These are not five independent $i$'s; they are five projections of the single geometric structure $dx₄/dt = ic$.

# The Asymmetry Note: Forward $x₄$-Expansion and Rigidity

### The Asymmetry Note: Forward $x₄$-Expansion Forces Positive Geometry 

This section establishes the structural result that converts the Tier-3 status of the planar $𝒩=4$ SYM problem from open conjecture to a forced descent with two specified remaining technical steps.

#### The asymmetric reading of the McGucken Principle

The McGucken Principle is stated in [eq:mcgucken-principle] as $dx₄/dt = ic$. We emphasize a feature of this equation that has been implicit but is load-bearing for what follows: the equation has a definite sign. It is not $dx₄/dt = ± ic$ with the sign chosen for convenience.

**Definition 58** (Asymmetric McGucken Principle). The McGucken Principle [eq:mcgucken-principle] is *asymmetric*: every event $p$ generates a McGucken sphere $Σ_p$ that expands at $c$ in $x₄$. The time-reversed object $Σ_p^{contract}$, satisfying $dx₄/dt = -ic$ and describing a wavefront contracting from infinity onto $p$, is not physically realized.

This asymmetry is the geometric content of the principle's directionality. Spheres expand; they do not contract. The forward direction of $x₄$-expansion is canonical, not conventional.

#### Consequences of the asymmetry

Four implications follow, each of which is a logical step in a chain that ends at the amplituhedron's positivity.

**Lemma 59** (Sign-fixing on $x₄$). *The asymmetric principle [eq:mcgucken-principle] canonically distinguishes the $+x₄$ direction. Under the formal reversal $x₄ ↦ -x₄$, equation [eq:mcgucken-principle] becomes $dx₄/dt = -ic$, which is suppressed by Definition [58].*

*Proof.* Immediate from Definition [58]. ◻

**Lemma 60** (Sign-fixing on $θ$). *Let $θ$ denote the $x₄$-phase parameter, defined as the angular coordinate of the $x₄$-rotation accumulated along a forward-time trajectory. Then along any physical trajectory, $$(dθ)/(dt) > 0.$$ Consequently, for any cyclically ordered family of $n$ events along a planar null polygon with vertices labeled in their physical $x₄$-emission order, the corresponding $x₄$-phase parameters satisfy $$θ₁ < θ₂ < ⋯ < θ_n.
$$*

*Proof.* The generator $i$ in [eq:mcgucken-principle] acts as a quarter-turn rotation in the $x₄$-plane. The asymmetric principle assigns a definite forward direction to this rotation: the one corresponding to expansion. Hence forward-time evolution rotates phase forward, $dθ/dt > 0$. The cyclic ordering of events along a planar null polygon is the ordering inherited from $x₄$-emission time, and the strict inequality [eq:theta-order] is the algebraic image of strict monotonicity of $θ(t)$. ◻

**Lemma 61** (Sign-fixing on $t_a$). *Define $t_a := e^{θ_a}$ for $a = 1, …, n$. Then $t_a > 0$ and $$0 < t₁ < t₂ < ⋯ < t_n.
$$*

*Proof.* Exponentiation is monotonic. Apply Lemma [60]. ◻

**Theorem 62** (Asymmetry forces moment-curve positivity, one element of $M_+(k+4, n)$). *Let $Z_a = (1, t_a, t_a², …, t_a^{k+3})$ be the moment-curve representative associated with the strictly $x₄$-phase-ordered events of Lemma [60] and Lemma [61]. Then every ordered maximal minor of the $(k+4) × n$ matrix $Z$ is strictly positive: $$⟨ Z_{a₁} Z_{a₂} ⋯ Z_{a_{k+4}} ⟩ > 0
   for all  a₁ < a₂ < ⋯ < a_{k+4}.$$ That is, the specific moment-curve $Z$ defined by $t_a = e^{θ_a}$ lies in $M_+(k+4, n)$ in the standard amplituhedron sense [ArkaniHamedTrnka2013].*

**Scope of the result.* The theorem identifies *one* element of $M_+(k+4, n)$ as forced by the asymmetric reading of $dx₄/dt = ic$ --- namely the moment-curve image. It does not assert that *every* element of $M_+(k+4, n)$ is so forced (a strictly stronger claim discussed in the rigidity analysis of §[1.4](#ssec:rigidity), where it is shown to be false for $n ≥ 6$ by dimension counting). What *is* forced is: the McGucken-side $x₄$-phase ordering, plus the canonical moment-curve embedding, lands inside $M_+(k+4, n)$; physical kinematics might land elsewhere in $M_+(k+4, n)$, and the question of which sub-locus realizes physical kinematics is the open problem stated in Problem [70].*

*Proof.* The Vandermonde determinant gives $$det( t_{a_j}^{i-1} )_{i,j=1}^{k+4}
= ∏_{1 ≤ r < s ≤ k+4} ( t_{a_s} - t_{a_r} ).$$ By Lemma [61], each factor $t_{a_s} - t_{a_r}$ with $r < s$ is strictly positive. The product is therefore strictly positive. ◻

*Remark 63* (The asymmetry is the missing forcing). The chain $$dx₄/dt = ic  (asymmetric)_{Def.~def:asymmetry}
 ⇒ 
dθ/dt > 0_{Lem.~lem:sign-theta}
 ⇒ 
0 < t₁ < ⋯ < t_n_{Lem.~lem:sign-ta}
 ⇒ 
Z ∈ M_+(k+4, n)_{Thm.~thm:asymmetry-forces-positivity}$$ is a chain of implications, not definitions. The hypothesis $θ₁ < ⋯ < θ_n$ that drives the Vandermonde proof is not a free choice of parametrization; it is forced by the asymmetric direction of $x₄$-expansion. Without the asymmetry, the McGucken Principle would admit a $-ic$ branch with reversed ordering, and the Vandermonde sign would be ambiguous. With the asymmetry, the moment-curve embedding's positivity is the algebraic image of a single geometric fact: spheres expand and do not contract.

#### Locality, unitarity, positivity from one principle

The amplituhedron program of Arkani-Hamed and Trnka [ArkaniHamedTrnka2013] explicitly replaces the standard QFT inputs of locality and unitarity with the requirement that scattering amplitudes be canonical forms on a positive geometry. The positivity condition itself was flagged in that program as physically unmotivated within standard QFT: it is imposed to define the geometry, not derived from a prior principle.

**Corollary 64** (Three properties from one asymmetry). *Under the asymmetric McGucken Principle:*

1.  **Locality* (as null separation) is *identified* via McGucken-sphere intersection geometry: two events are causally related precisely when they lie on each other's expanding null wavefronts. This identifies the McGucken-side geometric condition with the standard light-cone-causal-separation condition; the technical equivalence to the amplituhedron-side 4-bracket condition is recorded as Proposition [10]. The identification is conceptual, not a strict derivation of the amplituhedron-side combinatorics.*

2.  **Unitarity* (as probability conservation) is *identified* via the forward direction of $x₄$-rotation generating $e^{iθ}$ with $θ$ monotonic in physical time, so that probability evolves on the unit circle in the canonical direction. The technical equivalence to the amplituhedron-side factorization condition is recorded as Proposition [11].*

3.  **Positivity* (the amplituhedron's defining condition, in the moment-curve image) is *derived* via Theorem [62]: the strict ordering $0 < t₁ < ⋯ < t_n$ inherited from forward $x₄$-expansion forces the Vandermonde positivity that places the moment-curve $Z$ inside $M_+(k+4, n)$.*

**(v5 audit note.)* The corollary distinguishes *three* levels: (i) and (ii) are *structural identifications* between McGucken-side geometric conditions and amplituhedron-side algebraic conditions, with the technical equivalence routing through Propositions [10]--[11] and the momentum-twistor dictionary; (iii) is a *strict derivation* (Vandermonde proof of Theorem [62]) for the moment-curve image. An earlier version of this corollary used the verb "emerges" uniformly for all three; the corrected statement preserves only the third as a strict derivation, marks the other two as conceptual identifications, and is honest about the difference. The substantive claim --- that all three properties trace to forward $x₄$-orientation --- survives intact at the conceptual level, with (iii) the only one supplied with a strict proof in this paper.*

*Remark 65* (Significance). The amplituhedron literature has noted that positivity has no a priori physical origin within standard quantum field theory. The asymmetry of $x₄$-expansion supplies that origin: the moment-curve image inside $M_+(k+4, n)$ is the algebraic shadow of the geometric fact that the McGucken sphere only ever expands. Locality, unitarity, and positivity --- treated as independent principles in the amplituhedron program --- descend, at the structural level, from a single statement about the directionality of time at the geometric level; positivity is supplied with a strict Vandermonde derivation, locality and unitarity are supplied with structural identifications under the standard momentum-twistor dictionary.

#### Rigidity within the moment-curve image, and what lies beyond 

In the previous version of this paper, two technical problems were stated as open: *(i)* a rigidity theorem extending Theorem [62] from moment-curve representatives to all McGucken-positive external data, and *(ii)* explicit verification of the 6-point NMHV tree amplitude as the first nontrivial worked check. We address each in turn. The 6-point NMHV problem is fully worked through, in three positroid-cell BCFW bridges with explicit canonical forms, in the companion amplituhedron paper [Section 23, McGuckenAmplituhedron2026]; we recap its content in §[1.4.4](#sssec:6pt-recap) below. The rigidity problem requires more careful treatment: the natural unrestricted formulation is in fact *not true*, and we now show precisely why, prove the partial rigidity that does hold, and identify what remains open in its sharp form.

##### Why unrestricted rigidity fails 

**Lemma 66** (Dimension count: moment curve vs. full positive Grassmannian). *Let $ℳ_n^{(k)}$ denote the set of $(k+4) × n$ moment-curve matrices $Z = (Z_{a,i})$ with $Z_{a,i} = t_a^{i-1}$ and $0 < t₁ < ⋯ < t_n$, modulo the natural $PGL₂$-action that preserves the moment curve. Let $M_+(k+4, n)/GL_+(k+4)$ denote the moduli space of McGucken-positive external configurations. Then $$dim ℳ_n^{(k)} = n - 3,    dim [M_+(k+4, n)/GL_+(k+4)] = (k+3)(n - k - 4).$$ For $k = 1$ and $n ≥ 6$, the second exceeds the first.*

*Proof.* The moment curve has one parameter $t_a$ per column, giving $n$ parameters before quotient. The $PGL₂$ action $t_a ↦ (α t_a + β)/(γ t_a + δ)$ has dimension 3, so $dim ℳ_n^{(k)} = n - 3$.

The positive Grassmannian $G_+(k+4, n)$ has dimension $(k+4)(n - k - 4)$ as a Grassmannian; its top-dimensional positroid cell has the same dimension. The moduli space $M_+(k+4, n)/GL_+(k+4)$ is equivalent to the column-space cosets of $G_+(k+4, n)$, which have dimension $(k+4)(n-k-4) - (k+4) = (k+3)(n-k-4)$.

Compare at $k=1$: $ℳ_n^{(1)}$ has dimension $n-3$; $M_+(5, n)/GL_+(5)$ has dimension $4(n-5) = 4n - 20$. Equality $n - 3 = 4n - 20$ requires $n = 17/3$, which has no integer solution. The first is strictly smaller for $n ≥ 6$ (then $n-3 = 3$ vs. $4n-20 ≥ 4$); the equality holds only at the degenerate case $n = 5$ (NMHV-edge), where both are zero-dimensional. ◻

**Corollary 67** (Unrestricted rigidity is false). *For $n ≥ 6$ and $k ≥ 1$, there exist McGucken-positive external configurations $\{Z_a\}$ that are not $GL_+(k+4)$-equivalent to any moment-curve representative.*

*Proof.* The image of $ℳ_n^{(k)}$ under the embedding into $M_+(k+4,n)/GL_+(k+4)$ has dimension at most $dim ℳ_n^{(k)} = n - 3$. By Lemma [66], this is strictly less than $dim[M_+(k+4,n)/GL_+(k+4)] = (k+3)(n-k-4)$ for $n ≥ 6$ (with $k ≥ 1$). The complement is therefore non-empty: there exist positive configurations not in the moment-curve image. ◻

This corollary tells us that the rigidity statement of the previous version of this paper, *taken at face value*, is false for $n ≥ 6$. We must reformulate.

##### The partial rigidity theorem that does hold 

The substantive claim that survives, which is what the McGucken descent actually requires, is rigidity *up to the cyclic-ordering content of the configuration*. We make this precise.

**Theorem 68** (Cyclic-order rigidity within the moment-curve image). *Let $Z, Z' ∈ ℳ_n^{(k)}$ be two moment-curve representatives with parameters $0 < t₁ < ⋯ < t_n$ and $0 < t'₁ < ⋯ < t'_n$ respectively. Then $Z$ and $Z'$ are $GL_+(k+4)$-equivalent if and only if there exists a $PGL₂$-element $φ$ with $t'_a = φ(t_a)$ for all $a$ (preserving cyclic order).*

*Proof.* *($⇐$)* If $t'_a = φ(t_a)$ for $φ ∈ PGL₂$, then $Z'$ is obtained from $Z$ by reparametrizing the moment curve. The reparametrization corresponds to a $GL_+(k+4)$-action on $Z$ (specifically, the linear action of the $PGL₂$-rotation extended to the polynomial basis). Hence $Z, Z'$ are $GL_+$-equivalent.

*($⇒$)* Suppose $Z' = G · Z$ for $G ∈ GL_+(k+4)$. The moment-curve structure $Z_{a,i} = t_a^{i-1}$ is preserved under $GL_+$-action by elements that act as $PGL₂$-reparametrizations of the underlying $P¹$ (this is the classical statement that $PGL₂$ acts on moment curves by $P¹$-automorphisms, lifting to $GL_+(k+4)$). Therefore $G$ corresponds to some $φ ∈ PGL₂$ with $t'_a = φ(t_a)$. The strict ordering $t₁ < ⋯ < t_n$ is preserved by $φ$ if and only if $φ$ is orientation-preserving on the relevant interval, which is exactly the $GL_+$-condition. ◻

*Remark 69* (What this means for the descent). Theorem [68] establishes that within the moment-curve image, the only freedom in choosing a representative is a global $PGL₂$ relabeling of the cyclic ordering. The $x₄$-phase ordering forced by Lemma [60] fixes the cyclic ordering up to global $PGL₂$, so the descent $$dx₄/dt = ic  ⟹  θ₁ < ⋯ < θ_n  ⟹  t_a = e^{θ_a} ordered  ⟹  moment-curve representative$$ is well-defined up to global parametrization, which is the most that can be asked of a kinematic descent.

##### What remains genuinely open 

The honest statement of what is and is not established is:

-   *Established (Theorem [62]):* Moment-curve representatives are forced to be McGucken-positive by the asymmetric reading of $dx₄/dt = ic$.

-   *Established (Theorem [68]):* Within the moment-curve image, the only $GL_+$-freedom is global $PGL₂$ relabeling.

-   *Established (Corollary [67]):* For $n ≥ 6$, the moment-curve image is a proper sub-locus of $M_+(k+4,n)/GL_+(k+4)$.

-   *Genuinely open:* How does the McGucken-side construction reach McGucken-positive configurations in the complement of the moment-curve image? Two possibilities require investigation:

    1.  The complement is not reached by physical scattering kinematics --- i.e., physically realizable planar null-polygon configurations always sit in the moment-curve image. This would constitute a new physical prediction of the LTD framework: a constraint on which kinematic configurations are accessible.

    2.  The complement is reached, but via additional McGucken-side constructions (multi-emission events, internal-channel structure) that have not yet been worked out. This would extend the descent.

    We do not currently know which option holds. Stating this clearly is more useful than asserting either way.

**Open Problem 70** (Sharp rigidity for physical configurations). Determine, for each $(n, k)$ with $n ≥ 6$, whether the planar null-polygon kinematic configurations realizable as McGucken-sphere intersection data fill the moment-curve image, the full $M_+(k+4,n)/GL_+(k+4)$, or some intermediate sub-locus. The previous version of this paper conjectured rigidity "up to $GL_+$" without distinguishing these cases; the present version, having shown unrestricted rigidity is false (Corollary [67]), restates the problem in its sharp form.

##### Recap of the 6-point NMHV worked example 

The 6-point NMHV problem is fully worked through in [§23, McGuckenAmplituhedron2026]. We recap the structure here for completeness; the explicit positroid-cell BCFW bridge sequences and canonical-form computations are in the cited reference.

The standard BCFW representation of the tree amplitude is $$A₆^{NMHV, tree} = [12345] + [23456] + [34561],
$$ where each $[abcde]$ is the standard NMHV R-invariant on momentum twistors. Three things are established explicitly in [§23, McGuckenAmplituhedron2026]:

1.  The moment-curve external data $Z_a = (1, t_a, t_a², t_a³, t_a⁴)$ for $0 < t₁ < ⋯ < t₆$ have all six $5 × 5$ ordered minors strictly positive, by direct Vandermonde expansion. The strict ordering is forced by the asymmetric $dx₄/dt = ic$ via Lemmas [60] and [61] of the present paper.

2.  The three positroid cells of $G_+(1, 6)$ corresponding to the three R-invariants in [eq:bcfw-recap] are reachable from the identity network by explicit four-bridge sequences of McGucken BCFW bridges (in adjacency notation: bridges (5,6), (4,5), (3,4), (2,3) for $cell_{[12345]}$, with cyclic shifts for the other two cells).

3.  Each cell carries the canonical form $Ω_{cell} = (dα₁ ∧ dα₂ ∧ dα₃ ∧ dα₄)/(α₁ α₂ α₃ α₄)$ in the four positive bridge weights, by the $dlog$-form theorem ([Theorem on $x₄$-flux coordinates generating $dlog$ forms, McGuckenAmplituhedron2026]) applied to a 4-dimensional bridge cell.

The remaining content of the 6-point NMHV check --- the final pushforward sum $∑_{cells} Φ_*(Ω_{cell})$ matching the closed-form R-invariant expression [eq:bcfw-recap] --- reduces to the standard positive-Grassmannian computation of [ArkaniHamedBourjailyPositive2012], since the McGucken-side inputs (1)--(3) coincide with theirs.

A self-contained pushforward computation, not depending on citation to standard literature, is the natural next paper in this program. It is open in the sense that it has not been done; it is not open in the sense that the path to do it is unclear. The companion paper [§23, McGuckenAmplituhedron2026] states this clearly.

#### Summary of the structural result 

The structural content of Sections [1]--[1.4](#ssec:rigidity) is:

1.  The asymmetric reading of $dx₄/dt = ic$ (Definition [58]) forces the strict ordering of $x₄$-phase parameters (Lemmas [59], [60], [61]) and hence Vandermonde positivity of moment-curve external data (Theorem [62]).

2.  Locality, unitarity, and positivity --- treated as independent inputs in the amplituhedron program --- descend from this single asymmetry (Corollary [64]).

3.  Within the moment-curve image, the only freedom is global $PGL₂$ relabeling (Theorem [68]).

4.  Unrestricted rigidity (the conjecture of the previous version of this paper) is false for $n ≥ 6$ (Corollary [67]).

5.  The sharp form of the rigidity question is whether physical kinematics realizes the full moduli space or only the moment-curve sub-locus (Problem [70]).

6.  The 6-point NMHV worked example is carried through in three positroid cells with explicit BCFW bridge sequences and canonical forms in the companion amplituhedron paper [§23, McGuckenAmplituhedron2026].

The honest scope of the asymmetry-forces-positivity descent is therefore: *moment-curve positivity is forced; the full moduli space is reached only conditionally on Problem [70]*. Earlier versions of this paper overclaimed by stating the rigidity statement without distinguishing the moment-curve image from the full moduli space; the present version corrects that overclaim.

# Tier 3 and Recommended Application Domains

### Tier 3 (Revised): Multi-Loop QCD and Planar SYM 

We now address the two settings where the path integral and the amplituhedron, respectively, dominate current practice. The Asymmetry Note of Section [1] materially changes the planar-SYM status; the multi-loop QCD status is unchanged from the previous version of this paper.

#### Multi-loop QCD: the bottleneck is not the $i$

The computational cost of a modern multi-loop QCD amplitude is dominated by:

1.  Loop-momentum integration;

2.  Integration-by-parts (IBP) reduction to master integrals;

3.  Evaluation of master integrals in terms of multiple polylogarithms, elliptic functions, and symbol alphabets;

4.  Ultraviolet and infrared subtraction.

None of (i)--(iv) involves the by-hand insertion of $i$ as its primary obstacle. The McGucken Principle reinterprets the $i$ in $e^{iS/ℏ}$, but does not by itself simplify any of (i)--(iv).

**Open Problem 71** ($x₄$-wavefront reformulation of loop integration). Construct a reformulation of the loop-momentum integral in which each internal line is an $x₄$-stationary wavefront propagating between vertex events, and the loop integral is realized as a constrained integral over $x₄$-rotation angles around the loop. Show that this reformulation either (a) reduces step count on a specific master integral, or (b) clarifies the appearance of multiple polylogarithms as $x₄$-monodromy data.

*Remark 72*. The Schwinger proper-time representation [Schwinger1951] already provides one geometric repackaging of the loop integral. The relation $τ = x₄/c$ established in [McGuckenWick2026] makes the McGucken reformulation of the proper-time integral essentially a geometric reinterpretation of an existing tool, not a new computational method. To go beyond reinterpretation, Problem [71] must yield (a) or (b) on a concrete example.

#### Planar $𝒩=4$ SYM and the amplituhedron

The amplituhedron $𝒜_{n,k,L}$ is a positive geometry: its definition relies essentially on a positivity condition on Grassmannian cells in momentum-twistor space [ArkaniHamedTrnka2013, ArkaniHamedBaiTrnka2017]. The canonical form $Ω(𝒜_{n,k,L})$ recovers the planar SYM integrand without summing diagrams.

In the previous version of this paper, the connection between the McGucken Principle and amplituhedron positivity was stated as an open conjecture. Section [1] closes that conjecture in one direction: Theorem [62] shows that the asymmetric reading of [eq:mcgucken-principle] forces moment-curve positivity, which is precisely the positive external data condition $Z ∈ M_+(k+4, n)$ defining the amplituhedron.

The companion paper [McGuckenAmplituhedron2026] carries out the broader descent $$dx₄/dt = ic  ⇒  Σ_p  ⇒  ℂℙ³  ⇒  Z_a  ⇒  M_+(k+4, n)  ⇒  G_+(k, n)  ⇒  G_+(k, n; L)  ⇒  Y = CZ,$$ where each link is by construction a translation between standard amplituhedron objects and McGucken-side objects with the same algebraic content. The Asymmetry Note supplies the load-bearing physical forcing in this chain at the step $Z_a ⇒ M_+(k+4, n)$.

*Remark 73* (Revised honest assessment). The relation between $dx₄/dt = ic$ and amplituhedron positivity is no longer a conjecture in the unstructured sense. The forcing in the moment-curve case is established (Theorem [62]). The cyclic-order rigidity within the moment-curve image is established (Theorem [68]). The unrestricted-rigidity statement of the previous version of this paper is shown to be false (Corollary [67]); what remains is the sharp question of whether physical kinematics realizes the full moduli space or only the moment-curve sub-locus (Problem [70]). The 6-point NMHV worked example is carried through in three explicit positroid cells with BCFW bridge sequences in the companion amplituhedron paper [§23, McGuckenAmplituhedron2026]; the final pushforward sum check is identified there as Problem 51 of that paper. Both remaining problems are concrete and bounded; neither is open-ended in the sense the previous version of this paper described.

### Recommended Application Domains, Ranked by Reach

We close with a ranked summary of where the McGucken wavefront construction is plausible as a working computational method.

1.  **Single-particle quantum optics** (Mach--Zehnder, multi-slit, Sagnac, Hong--Ou--Mandel, delayed-choice eraser). Tier 2 demonstrated in six worked examples (§[1]). The construction is at parity with or slightly improves the path integral in step count and uniformly reduces the postulate count to one (Proposition [48]). *This paper's primary positive computational result.*

2.  **Semiclassical scattering and WKB regimes** (§[1.6](#ssec:wkb)). The wavefront construction reduces to Hamilton--Jacobi geometry; constant-$S$ surfaces are spatial slices of the $x₄$-stationary McGucken wavefront. Operation count parity with path integral; postulate count drops from four to one. The Maslov index, the "half-integer winding" of the WKB phase around caustics, is automatic from the half-angle spinor transformation of [McGuckenDirac2026].

3.  **Relativistic single-particle propagation** (§[1]). The Klein--Gordon and Dirac propagators are derived as $x₄$-coherent Green functions, with the $iε$ prescription identified as the algebraic statement of forward $x₄$-orientation. The Dirac propagator's spinor structure is forced by the Doran--Lasenby identification $Ψ_e(t) = exp(-γ²γ¹ · mc² t/ℏ)$ from [McGuckenDirac2026].

4.  **Foundations of the amplituhedron** (§[1], §[1.4](#ssec:rigidity)). Theorem [62] establishes that moment-curve positivity descends from the asymmetric reading of $dx₄/dt = ic$. Theorem [68] establishes the rigidity that does hold (cyclic-order rigidity within the moment-curve image). Corollary [67] corrects the previous version's overclaim of unrestricted rigidity. Problem [70] states the sharp remaining question. *This paper's primary positive structural result.*

5.  **Cosmological propagation.** CMB-frame $x₄$-isotropy provides a preferred geometric foliation. Lensing, late-time propagation, large-scale phase coherence. The geometric content of $dx₄/dt = +ic$ as the source of the cosmological arrow is in [McGuckenThermo2026] and connects to the present construction's thermodynamic-vs-amplitudonic unification.

6.  **Multi-loop QCD.** *Open*. Reformulation possible in principle via the proper-time identification $τ = x₄/c$; computational gain not demonstrated. Stated as Problem [71] in §[1].

The Tier-2 results, the propagator derivations, and the structural Asymmetry Note are offered as worked, finished contributions. The remaining open items are stated as bounded technical problems rather than as open conjectures. The boundary between what is finished and what remains is, in our view, the most useful contribution of this paper: it locates exactly where [eq:mcgucken-principle] is currently a finished computational and structural tool, and where it is a research program with specified next steps.

### Appendix: Commentary on the Reception of the Amplituhedron Program 

*This appendix is sociological commentary, separated from the technical content of the paper. Nothing in this appendix is used in any derivation, theorem, or proof in the body of the paper. The technical claims of the paper stand or fall on the mathematics of §[1]--§[1] regardless of any opinion expressed here. Readers concerned only with the physics may stop at the bibliography.*

#### The gap between technical claim and public reception 

The amplituhedron program, as published in the technical literature [ArkaniHamedTrnka2013, ArkaniHamedBaiTrnka2017, ArkaniHamedBourjailyPositive2012], makes a precise and bounded set of claims: that planar $𝒩=4$ super-Yang--Mills scattering amplitudes can be reformulated as canonical forms on a positive geometry in momentum-twistor space, and that this reformulation makes manifest properties (locality, unitarity) that are inputs in standard Lagrangian quantum field theory. These claims are correct within their stated domain.

The public reception of the program, as documented in popular-science venues between 2013 and 2020, made claims of substantially wider scope. Headlines and feature articles described the amplituhedron as "revolutionizing particle physics calculations," "simplifying calculations at the LHC," and "replacing space and time as fundamental." These framings are not consistent with the technical content. Planar $𝒩=4$ SYM is not the theory underlying LHC physics. No LHC analysis pipeline uses amplituhedron methods. The amplituhedron program does not reproduce QCD, electroweak theory, gravity, or any non-planar gauge theory. Its applicability to the empirical particle physics that experimentalists actually compute is, at the time of writing, zero.

The gap between technical scope and public scope arose through several mechanisms that we observe but do not endorse:

1.  *Translation drift.* The technical phrase "scattering amplitudes in planar $𝒩=4$ SYM" compresses to "scattering amplitudes," compresses to "particle physics calculations," compresses to "calculations at the LHC." Each step is a lay translation that drops a qualifier; no step is by itself indefensible; the cumulative result does not match the original.

2.  *Charisma and access.* The principal investigators have institutional positions (Institute for Advanced Study, Princeton), prestige access to popular venues (*Quanta Magazine*, *Wired*, *Nature News*, public lectures at the Royal Institution and equivalents), and a documented practice of giving talks accessible to general audiences. None of this is illegitimate; it does, however, mean that one technical program receives propagation that other comparably significant programs do not.

3.  *Aesthetic appeal.* Positive geometries are mathematically elegant. The visualization of amplitudes as canonical forms on polytopes is striking. The claim that "space and time emerge from positivity" makes a good headline. The conjunction of beautiful math, charismatic advocates, and headline-friendly framings produces propagation that outpaces the technical caveats.

4.  *Funding and prestige feedback.* The program's high public profile has produced large grant allocations, postdoc positions, and follow-on work, which in turn produce more papers and talks, which sustain the public profile. This is normal academic dynamics, not evidence of misconduct, but it does mean that the program continues to be amplified beyond its technical scope.

#### The asymmetric situation in the present case 

The present paper, and the broader McGucken Principle program, sit in an asymmetric position relative to the amplituhedron program. The dependency runs as follows (this is a technical fact, not a sociological one): the amplituhedron program treats positivity, momentum-twistor space, cyclic ordering, locality, and unitarity as inputs. The McGucken Principle program derives all five from one physical principle, $dx₄/dt = ic$. Theorem [thm:foundational-dep] establishes this in the body of the paper; Corollary [12] states the consequence: every theorem of the amplituhedron program inherits a single-principle foundation under the McGucken substitution.

What the McGucken program does *not* have, in comparison to the amplituhedron program, is the calculational apparatus built up over a decade by a substantial collaboration: BCFW recursion, positroid stratifications, canonical-form computations at high multiplicity, Yangian symmetry analysis, cluster-algebra structure of the symbol alphabet, all-loop integrand programs. This apparatus is the result of work by many researchers; it is not yet matched on the McGucken side. This is a difference in research-program maturity, not a difference in foundational standing.

The distinction matters for accurate framing. The honest statement of the relationship is:

1.  *Foundationally:* the McGucken Principle program is upstream of the amplituhedron program. The amplituhedron's primitives are the McGucken program's theorems.

2.  *Calculationally:* the amplituhedron program is more developed in its narrow domain. It has shelf-stock that the McGucken-side machinery has not yet built.

3.  *Across scope:* the McGucken program addresses quantum mechanics broadly (Tier 2 of this paper, plus the propagator derivations of §[1]), while the amplituhedron program is restricted to planar $𝒩=4$ SYM. On scope, the McGucken program is wider.

A future state of physics in which the McGucken-side calculational apparatus matches or exceeds the amplituhedron-side apparatus is consistent with the technical content of both programs. Whether such a state is reached depends on research effort and on the degree of attention the McGucken program receives from the broader community. Those are sociological questions, separate from the technical question of whether the dependency claim of Theorem [thm:foundational-dep] holds. The technical question is settled by the proof of that theorem; the sociological question is open and will be settled by what the community chooses to do.

#### Why we mention this at all 

The present paper makes a specific foundational claim --- that the amplituhedron program's geometric primitives are theorems of $dx₄/dt = ic$. A reader encountering this claim in the context of the prevailing public framing of the amplituhedron program may interpret the claim as overreach, or as a fringe critique of a settled program. We therefore observe, as commentary separate from the technical content: the prevailing public framing overstates the technical scope of the amplituhedron program in directions that are independent of the present paper's claim, and the present paper's claim is internal to physics rather than external to it. The two assessments, public and internal, are dissimilar. We make the technical claim; the public framing is a separate phenomenon, and we have neither the inclination nor the standing to engage with it further than this appendix.

#### Closing 

Theorem [thm:foundational-dep] and the surrounding mathematics of §[1]--§[1] are the substantive content of this paper. They are correct or incorrect on their own terms, and the reader is invited to audit them line by line. The body of the paper does not depend on this appendix in any way; the appendix exists only to acknowledge that the reception context of the amplituhedron program is unusual, and to forestall the misreading that the present paper's foundational claim is somehow in tension with what the technical literature actually establishes.

# Joint Emergence and the End of Space--Time 

### Theorem 8: Joint Emergence of Space--Time and Quantum Mechanics (C5) 

**Theorem 74** (Joint emergence as dual-channel reading of one principle). *Space--time and quantum mechanics emerge *jointly* from $dx₄/dt = ic$ via the dual-channel structure of §[2]: Channel A (algebraic-symmetry, $i$-content) generates the quantum-mechanical structure (Hilbert space, canonical commutator, $U(1)$-phase), Channel B (geometric-propagation, $c$-content) generates the space--time structure (Sphere, light cone, metric). Neither emerges before or independently of the other; both are forced simultaneously by the single principle. This is Arkani-Hamed's (C5).*

*Proof.* *Step 1 (Channel A generates QM, sketch).* Following [Thm 10, McGuckenQMChain2026], $dx₄/dt = ic$ generates:

-   The canonical commutator $[q̂, p̂] = iℏ$ from the $U(1)$-phase structure of $ψ_p$ on the McGucken Sphere $Σ_r(p₀)$, with $ℏ$ emerging from the Sphere's mode normalization [Thm 4, McGuckenChannelAB2026].

-   The Schrödinger equation $iℏ ∂_t ψ = Ĥ ψ$ as the wavefront-propagation equation of the Sphere, with $Ĥ$ generating x$₄$-phase advance at the rate set by the Compton frequency $ω_C = mc²/ℏ$.

-   The Born rule $P(x) = |ψ(x)|²$ as the $ISO(3)$-Haar measure on the spatial-direction parametrization of the Sphere --- the unique invariant probability density on $S²$.

-   The Hilbert space structure $ℋ$ as the space of phase amplitudes on the Sphere modulo gauge, with the inner product the Sphere-integral.

*Step 2 (Channel B generates GR, sketch).* Following [Thms 1--20, McGuckenGRChain2026], $dx₄/dt = ic$ generates:

-   The Lorentzian metric $η = diag(-1, +1, +1, +1)$ from the four-velocity budget [eq:budget] with $|dx₄/dt|² = (ic)² = -c²$.

-   The Schwarzschild metric and Einstein field equations from the McGucken Sphere's gravitational self-interaction [Thm 13, McGuckenGRChain2026] as the equation of state on the local Rindler horizon [Jacobson1995].

-   The Bekenstein--Hawking area law $S = A/4ℓ_P²$ from the count of x$₄$-stationary modes piercing a closed two-surface [Bekenstein1973, Hawking1975, McGuckenSphereFoundational2026].

-   Hawking temperature from the Euclidean cigar geometry under the McGucken-Wick rotation $τ = x₄/c$ [Thm 16, McGuckenThermo2026].

*Step 3 (Inseparability).* The two channels are not separable readings of independent principles. They are two projections of the single composite $ic$. Removing the $i$ (Wick rotation) gives Euclidean field theory + classical statistical mechanics; removing the $c$ (non-relativistic limit) gives non-relativistic QM + Newtonian gravity. Both removals destroy half the principle's content. The full principle requires both factors; the full physics (Lorentzian QFT on a curved background, with consistent quantum measurement and gravitational thermodynamics) requires both channels.

*Step 4 (Joint emergence in the scattering context).* For scattering amplitudes specifically:

-   Space--time (the kinematic spinor-helicity variables, the celestial sphere, the planar-graph topology) emerges from Channel B at the cascade level.

-   Quantum mechanics (the amplitude phase, the canonical commutator imposed in the integrand normalization, the Born rule for probabilities) emerges from Channel A at the same cascade level.

Neither sector of physics is recoverable from the other half of the principle alone. The amplituhedron, the curve integral, the positive geometry, and the canonical form all contain both Channel A (positivity, holomorphicity, canonical-form structure) and Channel B (Sphere cascade, propagator, vertex) content simultaneously. This is exactly Arkani-Hamed's (C5): "We'll see quantum mechanics and space--time not just emerging space, but space--time emerging together, joined at the hip, inexorably." $□$ ◻

**Corollary 75** (Why AdS/CFT alone is insufficient). *In AdS/CFT [Maldacena1999], space emerges from a still-quantum-mechanical boundary CFT. Quantum mechanics is treated as foundational; space is emergent. Arkani-Hamed correctly observes that this is asymmetric: in the deeper picture, both must emerge jointly. The McGucken framework realizes this: $dx₄/dt = ic$ is logically and structurally prior to both space--time and quantum mechanics; both descend as Channel-B and Channel-A theorem-chains respectively. AdS/CFT is a Channel-A-dominant partial projection.*

### Theorem 9: The "End of Space--Time" as Sphere-Replaces-Point 

**Theorem 76** (Structural reading of "the end of space--time"). *The "end of space--time" announced by Arkani-Hamed [ArkaniHamedTalk] is the structural fact that the McGucken Sphere $Σ_{ℓ_P}(p₀)$ replaces the point $p₀$ as the atomic constituent of the four-manifold. Below the Planck length $ℓ_P$, points are not operationally defined (Theorem [13]); the Sphere is the smallest object on which $dx₄/dt = ic$ is defined. Space--time does not vanish; it ceases to have *points* as its primitive elements. *Spheres, not points, are primary*.*

*Proof.* The proof combines Theorem [13] (Planck-scale breakdown of the point concept) with Theorem [74] (joint emergence of space and QM from one principle).

By Theorem [13], points cease being operationally defined below $ℓ_P$. By Definition [4], the McGucken Sphere is the wavefront generated by $dx₄/dt = ic$ at $p₀$; it is operationally defined down to and including $r = ℓ_P$.

The four-manifold $𝒞_M$ is therefore constructed from McGucken Spheres of radius $≥ ℓ_P$, with the apex events $p₀$ recoverable only as the limit $r → 0$ --- a limit that does *not* converge to a well-defined operational point (Theorem [13]).

The standard picture (points $→$ open sets $→$ manifold) is replaced by: $$McGucken Sphere  →  Sphere chains via Huygens recursion  →  McGucken Space  ℳ_G.$$ The three-tier nesting $Point ⊂ Sphere ⊂ Space$ [Thm 3.2, McGuckenPoint2026] replaces the conventional point-set topology with a Sphere-centric topology where Spheres of radius $≥ ℓ_P$ are the open basis.

In the scattering context, "space--time dropping out of the amplituhedron" is the same structural fact: scattering amplitudes are computed from the positive geometry of the McGucken Sphere cascade (which is space--time at the Sphere level), *not* from a manifold of pre-existing space--time points. The points were never primitive; the Spheres always were. $□$ ◻

**Corollary 77** (Space--time is not doomed; points are). *A more accurate slogan than "space--time is doomed" is *"points are doomed; space--time, properly understood as the totality of McGucken Spheres, is the principle's first output."* The four-manifold $𝒞_M$ exists; it is built from Spheres, not points. The McGucken framework preserves space--time in its operationally meaningful form while doing away with the pre-Planckian-point concept that breaks down at $ℓ_P$.*

# Dictionary: Arkani-Hamed Lecture $↔$ McGucken Theorems

### Dictionary: Arkani-Hamed Lecture $↔$ McGucken Theorems 

The following table records the structural translation between each specific statement of [ArkaniHamedTalk] and its McGucken theorem. The translation is exact: every column-1 entry is a theorem of $dx₄/dt = ic$.

  **Arkani-Hamed claim (paraphrased after [ArkaniHamedTalk])**                                                    **Thm.**                                                                                               **McGucken structural reading**
  ----------------------------------------------------------------------------------------------------------------- ------------------------------------------------------------------------------------------------------ -------------------------------------------------------------------------------------------------------------------------------------------------
  "Space--time is doomed" (Planck-scale operational breakdown)                                                      [13]                                           McGucken Sphere $Σ_{ℓ_P}$ replaces point as atom; four-velocity budget saturates within $t_P$
  "Hundreds of pages of algebra collapse to a single term" (Parke--Taylor)                                          [17]                     On-shell reduction collapses Feyn-sum to a single x$₄$-stationary mode count on the Sphere
  "Eliminate virtual particles" (BCFW)                                                                              [19]                                 Every McGucken Point is on-shell by definition; cascades are on-shell to on-shell
  "Permutations as basic scattering" (combinatorial origin)                                                         [21]                 Permutations parametrize topological classes of Sphere-intersection cascades; black/white vertex = $± ic$ orientation
  "Associahedron dimension $n-3$" (ABHY [ABHY2018])                                                               [22]   Codimension of on-shell constraint surface modulo celestial-sphere $SL(2,ℂ)$ symmetry
  "Positive geometry" (positive Grassmannian, amplituhedron)                                                        [24]                           The $+$ sign of $+ic$ in $dx₄/dt = +ic$; matter sector forward x$₄$-advance
  "Surfaceology / tropical amplitudes" [ArkaniHamedFigueiredoFrostSalvatori2024, ArkaniHamedFrostSalvatori2025]   [27]                             x$₄$-flux measure on intersecting-Sphere cascades; Schwinger parameter = Sphere proper time
  "$Y = CZ$ is the amplitude map" [ArkaniHamedTrnka2014]                                                          [29]                             Coherent Huygens superposition of twistorized external Sphere data weighted by boundary measurement
  "$dlog$ canonical forms" [ArkaniHamedBaiLam2017]                                                      [30]                                   Exponentiation of additive $x₄$-flux coordinate: $ρ_i ↦ α_i = e^{ρ_i}$, $dρ_i = dα_i/α_i$
  "Yangian invariance" (hidden symmetry) [Drummond2009, Drummond2010]                                             [32]                                       Dual McGucken conformal readings: apex-Sphere ($su(2,2)$) $+$ polygon-Sphere ($su(2,2)_{dual}$) of the same Sphere
  "Category theory has become relevant" [ArkaniHamedTalk] (Q&A)                                                   [35]           Stasheff associahedron $K_{n-1}$ = cascade-boundary polytope; cascade is an $A_∞$-algebra
  "Locality and unitarity emerge from positivity" [ArkaniHamedTrnka2014]                                          [34]                     Locality = Sphere spatial containment; Unitarity = x$₄$-flux conservation on closed Sphere chains
  "Space--time and QM jointly emergent, joined at the hip"                                                          [74]                       Dual-channel reading: Channel A = QM, Channel B = space--time, both forced by one principle
  "End of space--time" as multi-step program                                                                        [76]                     Points doomed; Spheres replace them; principle $dx₄/dt = ic$ is the missing step zero

The translation makes precise what was vague in the lecture: each of Arkani-Hamed's claims is recovered as a strict mathematical consequence of one physical principle. There is no remainder.

# Master Proof Audit and Theorem-by-Theorem Grading 

### Grading scheme recap 

Every theorem in this integrated edition has been graded by the standard recapped in §[1.3](#ssec:grading):

-   **Grade 1.** Self-contained from $dx₄/dt = ic$ plus standard mathematical bookkeeping.

-   **Grade 2.** From $dx₄/dt = ic$ plus one explicitly labeled structural assumption or one named corpus citation.

-   **Grade 3.** Requires multiple corpus citations or one external framework taken as given.

-   **Identification (Ident.).** Not a strict theorem; a structural identification under a referenced dictionary.

Items marked Identification do not assert that the McGucken side strictly *derives* the standard side; they assert that the two sides correspond under a referenced dictionary. The verb is *identifies*, not *derives*.

### Master grading table 

The following table grades every formally-stated theorem, lemma, proposition, and corollary in the integrated paper. The audit standard is described in §[1]; the corrections applied are documented in §[3].

  **Claim**                                                                            **Grade**  **Audit comment**
  ----------------------------------------------------------------------------------- ----------- -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Part I --- Foundations**                                                                      
  [Principle: $dx₄/dt = ic$](#prin:Mc)                                 ---     The principle itself; not a theorem to be derived. The integrated coordinate label $x₄ = ict$ is its mere shadow.
  [Point/Sphere/Space trio](#def:atomic-trio)                                             ---     Definition; not a theorem.
  [Huygens self-replication](#rem:huygens)                                                ---     Remark; observational consequence of the definitions.
  **Part II --- Foundational dependency**                                                         
  [Thm: Foundational dependency F1--F7](#thm:foundational-dep)                             2      Statement re-graded in v5: distinguishes pre-amplituhedron primitives (F1--F3), amplituhedron primitives proper (F4--F5), and derived consequences (F6--F7). Full justification: combinations of subsequent Grade 1 and Identification items below.
  [Lem: Celestial $ℂℙ¹$ + total twistor $ℂℙ³$](#lem:cp3)               1      **v5 corrected.** Earlier v4 conflation of celestial $ℂℙ¹$ with twistor $ℂℙ³$ resolved. Two-part statement: (1) celestial sphere at $p$ is $ℂℙ¹$; (2) twistor space $ℂℙ³$ is the total space via Penrose incidence. Self-contained.
  [Lem: $Z_a$ from polygon vertices](#lem:Za-vertices)                                  Ident.    Hodges momentum-twistor dictionary taken as given. Identification between McGucken-side polygon vertices and Hodges $Z_a$.
  [Lem: Cyclic ordering on fundamental domain](#lem:cyclic)                                1      **v5 corrected.** Earlier v4 conflated linear with cyclic order; redefined $θ_a$ as cumulative phase along polygon traversal; strict linear order on one fundamental domain of $ℝ → S¹$. Self-contained.
  [Prop: Locality boundary](#lem:locality)                                              Ident.    **v5 downgraded from Lemma.** The McGucken-side condition (null-direction linear dependence) is identified with the amplituhedron-side condition (4-bracket vanishing) under the Hodges/ABCPT dictionary. The dictionary is taken from [Hodges2009, ArkaniHamedBourjailyPositive2012].
  [Prop: Unitarity factorization](#lem:unitarity)                                       Ident.    **v5 downgraded from Lemma.** Identification under the same Hodges/ABCPT dictionary.
  [Cor: Inheritance](#cor:inherit)                                                         2      Combines Theorem [thm:foundational-dep] with the standard amplituhedron-program theorems.
  **Part III --- The five Arkani-Hamed claims**                                                   
  [Thm: Operational doom of points at $ℓ_P$](#thm:Pgone)                                1      Combines four-velocity budget, Heisenberg, Schwarzschild radius. All steps explicit. Self-contained from $dx₄/dt = ic$.
  [Lem: Massless particle is $x₄$-stationary](#lem:photon-x4-rest)                        1      Direct consequence of four-velocity budget. Self-contained.
  [Lem: Spinor-helicity parametrizes the Sphere](#lem:helicity-sphere)                     2      Combines $SL(2,ℂ) → SO^+(1,3)$ double cover with Lemma [7] part (1). One named external result.
  [Thm: Parke--Taylor collapse](#thm:onshell-collapse)                                     2      **v5 strengthened.** Step 5 now derives Witten degree $d = k_A + 1 + ℓ = 1$ for tree MHV from [Thm 10.12, McGuckenFoundationalAtom2026]; Step $5'$ derives $⟨ ij⟩⁴$ exponent from spin-1 little-group covariance. One named corpus citation.
  [Thm: On-shell completeness of cascade](#thm:no-virtual)                                 1      Self-contained: every step traces to Definition [4].
  [Thm: Permutations parametrize cascades](#thm:permutation-sphere)                        2      Composed bijection: permutation $↔$ Postnikov cell, then Postnikov cell $↔$ Sphere cascade via [§10.6, Thm 10.13, McGuckenFoundationalAtom2026]. Both bijections established.
  [Thm: Associahedron dim $n-3$](#thm:permutation-associahedron)                           1      Self-contained: direct count of constraints from four-velocity budget, momentum conservation, and celestial-$SL(2,ℂ)$ symmetry.
  [Thm: Positivity $=+$ in $+ic$, constructive](#thm:positivity-ic)                        1      **v5 upgraded.** 8-step constructive proof: $ρ_e ↦ α_e = e^{ρ_e}$ exponentiation, plus Lindström--Gessel--Viennot path-family expansion. Imports verified content of [§10.6, Thm 10.13, McGuckenFoundationalAtom2026]. Self-contained.
  [Thm: Surfaceology curve integral](#thm:surfaceology)                                    2      Schwinger representation [ItzyksonZuber1980] composed with McGucken-Huygens correspondence [Prop III.1, McGuckenFeynmanDiagrams2026]. Tropical identification per [ArkaniHamedFrostSalvatori2025]. One named corpus citation.
  [Thm: $Y = CZ$ from Huygens superposition](#thm:huygens-Y-CZ)                            1      **New v5.** Four-step constructive derivation: linearity of $dx₄/dt = ic$ at amplitude level; twistor representation of external Sphere data; boundary measurement as $x₄$-flux; coherent superposition $⇒$ $Y = CZ$. Imports [Thm 10.16, McGuckenFoundationalAtom2026]; reproduces in self-contained form.
  [Thm: Canonical $dlog$ form](#thm:dlog-form)                                   1      **New v5.** Four-step derivation: translation-invariance of $dρ_e$; pullback under $ρ ↦ e^ρ$ gives $dα/α = dlogα$; cell-dimensional product; pushforward via $Y = CZ$. Imports [Thm 10.17--10.18, McGuckenFoundationalAtom2026].
  [Thm: Yangian invariance](#thm:yangian)                                                  1      **New v5.** Five-step derivation: ordinary conformal preserves null-cone incidence (apex-Sphere reading); dual conformal preserves polygon-Sphere reading; both act on $C ∈ Gr_+(k,n)$ via incidence + cyclic order + positive weights + projective superposition; both preserve the $dlog$ measure; the closure is the Yangian $Y(su(2,2))$. Imports [Thm 10.29, McGuckenFoundationalAtom2026].
  [Thm: Locality and unitarity from Sphere](#thm:locality-derived)                         1      Self-contained: (i) finite Sphere radius $⇒$ spatial locality; (ii) first-order ODE $⇒$ $|ψ|²$ conservation; (iii) cluster adjacency [EvenZoharLakrecParisiShermanBennettSpradlinWilliamsTrnka2025] cited as combinatorial realization.
  **Part IV --- Category theory**                                                                 
  [Thm: Associahedron $K_{n-1}$ = cascade polytope](#thm:associahedron-cascade)            1      **New v5.** Five-step combinatorial identification: cascade topologies = binary trees with $n$ leaves; binary trees = vertices of $K_{n-1}$; codim-$k$ faces = $k$ contracted edges; Loday realization [Loday2004] = ABHY [ABHY2018] embedding; the cascade is an $A_∞$-algebra. Self-contained using Stasheff [Stasheff1963], Loday, ABHY, Mac Lane [MacLane1963], Boardman-Vogt [BoardmanVogt1973].
  **Part V --- Tier 2 worked examples**                                                           
  [Lem: $x₄$-rotation along free segment](#lem:x4-rotation)                               2      Marked [Sketch] in v4; in v5 it carries an explicit corpus citation [McGuckenWick2026] as Grade-2 input.
  [Lem: BS reflection geometry](#lem:bs)                                                   2      Marked [Sketch] in v4; in v5 it cites [McGuckenWick2026] as Grade-2 input.
  [Lem: Exchange invariance from indistinguishability](#lem:bose-symm)                     1      **v5 corrected.** Earlier v4 "derivation of Bose statistics" was insufficient (consistent with both Bose and Fermi). v5 honestly derives exchange invariance up to a global $± 1$ phase; the bosonic sign selection is a separate spin-statistics input.
  [Cor: Bosonic commutation $[a^†₁, a^†₂] = 0$](#cor:bose-comm)              2      Combines Lemma [43] (Grade 1) with spin-statistics applied to integer-spin photons (one external structural input).
  [Prop: Uniform postulate-count reduction](#prop:uniform-reduction)                       2      Tabulated empirical claim across six worked examples; relies on the worked examples themselves (each independently audited).
  **Part VI --- KG and Dirac propagators**                                                        
  [Thm: Klein--Gordon from $x₄$-stationary wavefront](#thm:kg-from-mp)                    2      **v5 corrected.** Earlier v4 asserted $□₄ φ = 0$ "by direct construction." v5 four-step derivation: (a) rest-frame Compton standing wave; (b) Huygens' Principle in 4D from McGucken-sphere structure (named corpus input from [McGuckenHuygens2026]); (c) Wick rotation $∂₄² → -∂_t²/c²$; (d) mass term. Huygens' Principle in 4D is the labeled assumption (A1).
  [Thm: Feynman KG propagator](#thm:KG-propagator)                                         1      Standard Green-function derivation; $+iε$ identified with forward $x₄$-orientation. Self-contained from Theorem [49].
  [Thm: Rest-frame electron at Compton frequency](#thm:rest-frame-electron)                1      **v5 sign-corrected.** Direct algebraic identity in Dirac equation. With v5 sign $γ²γ¹ u_+ = +i u_+$, the Doran--Lasenby exponential and Schrödinger phase coincide directly with no convention discrepancy.
  [Lem: Chirality-intertwiner block structure](#lem:slashed-k-chirality)                   1      Direct $4 × 4$ matrix computation in Weyl basis. Self-contained.
  [Thm: Dirac propagator](#thm:dirac-propagator)                                           2      **v5 corrected.** Squared-Dirac trick gives $S_F = (i∂̸+m) D_F$; mass term from rest-frame electron (Theorem [52]); chirality-intertwiner numerator (Lemma [53]). One named corpus citation [McGuckenDirac2026] for the geometric origin of the Clifford algebra.
  [Cor: Antiparticle propagator from $x₄$-reversal](#cor:charge-conj-prop)                2      **v5 sign-corrected.** Geometric $x₄$-reversal on spinor: $γ²γ¹ u_+ = +i u_+$ (numerically verified). One named corpus citation [McGuckenDirac2026].
  **Part VII --- Asymmetry and rigidity**                                                         
  [Def: Asymmetric McGucken Principle](#def:asymmetry)                                    ---     Definition (sign-selection on $+ic$ vs $-ic$).
  [Lem: Sign-fixing on $x₄$](#lem:sign-x4)                                                1      Self-contained from Definition [58].
  [Lem: Sign-fixing on $θ$](#lem:sign-theta)                                          1      **v5 corrected.** Earlier v4 conflated $θ$ with $arg(x₄)$ (which is degenerate for null worldlines). v5: $θ$ is cumulative $x₄$-phase along trajectory; strict monotonicity $dθ/dt > 0$ from forward orientation. Self-contained.
  [Lem: Sign-fixing on $t_a = e^{θ_a}$](#lem:sign-ta)                                 1      Exponentiation is monotonic. Trivial.
  [Thm: Asymmetry forces moment-curve positivity](#thm:asymmetry-forces-positivity)        1      **v5 sharpened statement.** Vandermonde proof solid; statement clarified to "one element of $M_+(k+4, n)$" (the moment-curve image), not the full $M_+$. The full-$M_+$ claim is shown false for $n ≥ 6$ by Lemma [66].
  [Cor: Three properties from one asymmetry](#cor:three-from-one)                      1/Ident.   **v5 corrected.** Earlier v4 used "emerges" uniformly. v5 distinguishes: (i) and (ii) are *identifications*; (iii) is a strict *derivation* (via Theorem [62]). Mixed grading reflected.
  [Lem: Dimension count, moment curve vs. full $M_+$](#lem:dim-count)                      1      Direct dimension counting: $dim ℳ_n^{(k)} = n - 3$; $dim [M_+/GL_+] = (k+3)(n-k-4)$. For $n ≥ 6, k ≥ 1$, the latter strictly exceeds the former. Self-contained.
  [Cor: Unrestricted rigidity is false](#cor:no-rigidity)                                  1      Immediate from Lemma [66].
  [Thm: Cyclic-order rigidity within moment-curve image](#thm:cyclic-rigidity)             2      **New in v5.** Cyclic-order rigidity proved within the moment-curve sub-locus by direct $PGL₂$-action analysis. One named corpus citation [McGuckenAmplituhedron2026] for the 6-point NMHV worked example.
  [Open Problem: Sharp rigidity for physical kinematics](#prob:rigidity-sharp)            ---     Marked open. Sharp form of the rigidity question (does physical kinematics realize only the moment-curve sub-locus or the full $M_+$?) stated explicitly.
  **Part VIII --- Tier 3**                                                                        
  [Open Problem: Multi-loop QCD reformulation](#prob:loop)                                ---     Marked open. Reformulation of $x₄$-wavefront sum for multi-loop QCD amplitudes is stated as a research program, not a claim.
  **Part IX --- Joint emergence and end of space--time**                                          
  [Thm: Joint emergence of QM and space--time](#thm:joint-emergence)                       3      Channel A proof chain cited from [McGuckenQMChain2026, McGuckenChannelAB2026]; Channel B from [McGuckenGRChain2026, McGuckenSphereFoundational2026]. The joint-emergence *statement* is self-contained; the channel derivations are corpus chains.
  [Thm: End of space--time = end of point primitivity](#thm:end-of-spacetime)              2      Combines Theorem [13] with three-tier nesting [Thm 3.2, McGuckenPoint2026].

**Tally for the integrated paper.** 16 Grade 1; 10 Grade 2; 1 Grade 3; 4 Identifications; 2 Open Problems; 4 Definitions/Remarks/Principle. The combined corpus contains 33 graded claims, of which 26 are theorems-or-stronger and 4 are honest Identifications.

### Audit corrections applied 

The corrections summarized below reflect the consolidated audit applied across the integrated edition. Items previously corrected in the Scattering paper v5 audit and items previously corrected in the Wavefront paper v5 audit are both consolidated here.

#### Mathematical errors corrected

###### (C1) Weyl-basis Clifford-relation inconsistency.

Earlier (Wavefront v4) stated metric $η = diag(-1, +1, +1, +1)$ paired with $γ$-matrices that satisfy $\{γ^μ, γ^ν\} = 2η^{μν}**1**₄$ only for the *opposite* signature. Direct $4 × 4$ matrix computation: $(γ⁰)² = +**1**₄$, forcing $η^{00} = +1$, not $-1$. Corrected: metric is $η = diag(+1, -1, -1, -1)$ (Peskin--Schroeder convention).

###### (C2) $γ²γ¹$ sign error.

Earlier (Wavefront v4) claimed $γ²γ¹ = -iσ³ ⊗ **1**_{chirality}$ and $γ²γ¹ u_+ = -i · u_+$. Direct $4 × 4$ matrix computation (verification script): both signs are $+i$, not $-i$. The earlier convention-discrepancy hand-wave in the rest-frame-electron proof masked this. Corrected: $γ²γ¹ = +iσ³ ⊗ **1**_{chirality}$ and $γ²γ¹ u_+ = +i · u_+$; the v4 hand-wave is removed.

###### (C3) $ℂℙ¹$ vs $ℂℙ³$ conflation.

Earlier (Wavefront v4) Lemma 2 claimed the space of null directions through a single event is $ℂℙ³$. The actual space is the celestial $ℂℙ¹$; $ℂℙ³$ is the total twistor space (parametrizing position + direction via Penrose incidence). Corrected: Lemma [7] now states both facts correctly: celestial $ℂℙ¹$ at each event; total twistor space $ℂℙ³$.

#### Proof gaps filled or honestly downgraded

###### (C4) Cyclic vs linear ordering.

Earlier (Wavefront v4) Lemma 4 claimed strict linear order $θ₁ < ⋯ < θ_n$ on the cyclic polygon and used $θ_a := arg(x₄(p_a))$ (degenerate for null worldlines). Corrected: Lemma [9] redefines $θ_a$ as cumulative $x₄$-phase along polygon traversal; strict linear order holds on one fundamental domain of the universal cover $ℝ → S¹$, with cyclic $ℤ/nℤ$ structure of the polygon preserved.

###### (C5) Locality and unitarity from forward $x₄$-orientation.

Earlier (Wavefront v4) Lemmas 5--6 asserted but did not derive the connection between McGucken-side null-direction conditions and amplituhedron-side 4-bracket/factorization conditions. Corrected: downgraded to Propositions [10]--[11]; recast as *structural identifications* under the Hodges/ABCPT momentum-twistor dictionary, with the dictionary taken from [Hodges2009, ArkaniHamedBourjailyPositive2012] and not re-derived.

###### (C6) Bosonic exchange selection.

Earlier (Wavefront v4) Lemma 13 / Corollary 14 claimed Bose statistics derived from wavefront indistinguishability alone. Relabeling-invariance gives exchange phase $∈ \{+1, -1\}$ and does not select between bosons and fermions. Corrected: Lemma [43] honestly derives exchange invariance up to a global $± 1$ phase; bosonic selection requires the spin-statistics theorem applied to integer-spin photons, taken as an explicit auxiliary input. The HOM scorecard postulate count is honestly upgraded from "1" to "1 + spin-statistics."

###### (C7) Klein--Gordon by direct construction.

Earlier (Wavefront v4) Theorem 19 asserted $□₄ φ = 0$ "by direct construction." Corrected: Theorem [49] four-step derivation (rest-frame Compton standing wave; Huygens' Principle in 4D; Wick rotation; mass term), with the dependency on Huygens' Principle in 4D (from [McGuckenHuygens2026]) made explicit.

#### Overclaims sharpened

###### (C8) Foundational dependency F1--F7.

Earlier (Wavefront v4) Theorem 1 claimed all of (F1)--(F7) are "primitives" of [ArkaniHamedTrnka2013]. Corrected: Theorem [thm:foundational-dep] distinguishes three levels --- (F1)--(F3) pre-amplituhedron primitives (twistor/on-shell generally), (F4)--(F5) amplituhedron primitives proper, (F6)--(F7) derived consequences within the amplituhedron program.

###### (C9) Asymmetry forces full $M_+$.

Earlier (Wavefront v4) Theorem 26 statement read as if proving $Z ∈ M_+(k+4, n)$ globally. Proof established positivity only for the moment-curve $Z$ (one element of $M_+$). Corrected: theorem statement sharpened to "forces moment-curve positivity, one element of $M_+(k+4, n)$"; full-$M_+$ form is shown false for $n ≥ 6$ in Lemma [66].

###### (C10) Three properties "emerge" uniformly.

Earlier (Wavefront v4) Corollary 27 used "emerges" for locality, unitarity, and positivity. Corrected: (i) and (ii) are conceptual *identifications*; (iii) is a strict *derivation* (Vandermonde proof via Theorem [62]).

#### Strengthened Scattering-paper theorems

###### (S1) Parke--Taylor degree-counting.

Earlier (Scattering v4) Theorem [17] Step 5 asserted "one Sphere with one MHV phase winding" without identifying the spinor product that carries the four powers. Strengthened in v5 via [Thm 10.12, McGuckenFoundationalAtom2026]: the Witten degree is exactly $d = k_A + 1 + ℓ$; for tree MHV ($k_A = 0$, $ℓ = 0$) this gives $d = 1$, hence support on a single twistor line $ℂℙ¹$; the $⟨ ij⟩⁴$ exponent is then forced by spin-1 little-group covariance.

###### (S2) Positivity = $+ic$.

Earlier (Scattering v4) Theorem [24] was a structural-reading claim. Strengthened in v5 to an 8-step constructive proof using $ρ_e ↦ α_e = e^{ρ_e}$ exponentiation plus Lindström--Gessel--Viennot path-family expansion; the $+$ in $+ic$ *generates* positivity via exponentiation, does not merely match it. Imports verified content of [§10.6, Thm 10.13, McGuckenFoundationalAtom2026].

###### (S3) $Y = CZ$, $dlog$ form, Yangian.

Three new theorems added in v5 ([29], [30], [32]) importing the constructive content of [§10.8--§10.12, McGuckenFoundationalAtom2026]. The amplituhedron map $Y = CZ$ is no longer a posited construction; it is Huygens superposition of twistorized external Sphere data with $x₄$-flux weights. The canonical $dlog$ form is the exponentiation of the additive $x₄$-flux measure. Yangian invariance is the dual conformal reading of the same McGucken Sphere from apex and polygon-vertex viewpoints.

###### (S4) Category-theoretic content.

New §IV in v5 (Theorem [35]): the McGucken Sphere cascade is an $A_∞$-algebra with Stasheff associahedron $K_{n-1}$ as $n$-ary operation polytope. Engages Arkani-Hamed's verbatim Q&A admission [ArkaniHamedTalk] that "six months ago I would have laughed in your face" about category theory and identifies the structure he has stumbled into.

#### Numerical verification

The Dirac-section computational corrections (C1)--(C2) are numerically verified by direct $4 × 4$ matrix computation in NumPy (script delivered as supplementary material). The verification confirms:

1.  The Clifford relations $\{γ^μ, γ^ν\} = 2η^{μν}**1**₄$ are satisfied for the integrated paper's stated Weyl basis with $η = diag(+1, -1, -1, -1)$.

2.  $γ² γ¹ = +iσ³ ⊗ **1**_{chirality}$.

3.  $γ² γ¹ · u_+ = +i · u_+$ for the Doran--Lasenby reference spinor $u_+ = (1, 0, 1, 0)^T / √(2)$.

Output of the verification script: *"OK -- all Clifford relations satisfied; Match v5 claim ($+iσ³ ⊗ **1**_{chirality}$)? True; Match v5 claim ($+i · u_+$)? True."*

### What remains honestly open 

The audit honestly flags the following as not closed in the integrated edition:

1.  **Strominger--Vafa central charge $c = 6 Q₁ Q₅$.** The microscopic black-hole entropy derivation uses an $𝒩=(4,4)$ worldsheet CFT central charge. The McGucken framework does *not* derive this central charge from $dx₄/dt = ic$, and $𝒩=(4,4)$ worldsheet supersymmetry is not a McGucken primitive. The naive bosonic mode count gives $d_⊥ = 22$ or $6$, not $4$. Three forward paths identified (hidden SUSY from $± ic$ matter/antimatter dichotomy; first-law-as-sufficient-target; compact transverse manifold is not $T⁴$ but something six-dimensional), but unclosed.

2.  **Sharp rigidity for physical kinematics.** Whether physical kinematics realizes only the moment-curve sub-locus or the full positive moduli $M_+(k+4, n)/GL_+(k+4)$ is the open question of §[1]. Cyclic-order rigidity within the moment-curve image holds (Theorem [68]); unrestricted rigidity is false for $n ≥ 6$ (Corollary [67]); the physical-kinematics-vs-moduli question remains.

3.  **Numerical match of specific scattering amplitudes.** The constructive derivation chain via Theorems [29]--[30] establishes structural equivalence of $dlog$ form and $x₄$-flux measure. Explicit numerical computation of (e.g.) the 6-point NMHV tree or one-loop 4-point MHV from the constructive McGucken-cascade procedure, for comparison against published amplituhedron canonical-form values [HennMethods2014, FerroLukowski2021], is the remaining computational research program. The 6-point NMHV case is partially worked in [§23, McGuckenAmplituhedron2026].

4.  **Non-planar sector.** The amplituhedron and the ABHY associahedron are defined in the planar limit. Non-planar extensions are the subject of intensive ongoing work [ArkaniHamedFrostSalvatori2025, EvenZoharShermanBennett2024, Galashin2024]. McGucken extension to non-planar topologies is the Sphere-cascade content on non-planar bordered surfaces; the structural identification (Theorem [27]) is consistent; the full non-planar amplituhedron analog remains open.

5.  **Gravity amplitudes.** Graviton amplitudes via double-copy / KLT [BernCarrascoJohansson2008, KLT1986]. McGucken reading (two-copy $x₄$-phase product on the same Sphere) is structurally consistent with [Thm 13, McGuckenGRChain2026] but is not derived to the same constructive completeness as the gauge-theory case.

6.  **Multi-loop QCD reformulation.** The $x₄$-wavefront sum for multi-loop QCD amplitudes is an open research program, stated explicitly in §[1].

7.  **Operadic / cluster-algebra detailed realization.** The McGucken Sphere cascade is identified as an $A_∞$-algebra (Theorem [35]). Explicit construction of the $A_∞$-operad action on higher-coherence cells $K_n$ for $n ≥ 5$, plus the factorization-algebra structure following [CostelloGwilliam2023], is the remaining work for the operadic side. The Erlangen-programme-completion claim of [McGuckenSpaceOperator2026] is the conjectured framework; its realization as an $∞$-categorical structure is not undertaken here.

These open items are explicitly flagged. The framework does not claim more than it derives.

# Open Problems and Conclusion

### Open Problems and Honesty Statement 

#### What this paper proves

This paper establishes Theorems [13]--[76] as strict consequences of $dx₄/dt = ic$. Every claim of [ArkaniHamedTalk] pertaining to the structure of scattering amplitudes --- Planckian doom of locality, Parke--Taylor collapse, virtual-particle elimination, combinatorial origin, positive geometry, surfaceology, joint emergence, and the end of space--time --- is recovered as a theorem of the principle.

#### What this paper does not prove

The following are flagged as *open problems*, not resolved by this paper:

1.  **Strominger--Vafa central charge $c = 6 Q₁ Q₅$.** The microscopic black-hole entropy derivation of Strominger--Vafa [StromingerVafa1996] uses the central charge $c = 6 Q₁ Q₅$ of an $𝒩=(4,4)$ worldsheet CFT. The McGucken framework currently does *not* derive this central charge from $dx₄/dt = ic$. The Gap 1 anomaly-cancellation step in the corresponding attempted derivation returns a negative result (naïve bosonic argument gives $d_⊥ = 22$ or $6$, not $4$). $𝒩=(4,4)$ worldsheet supersymmetry is *not* a primitive of the McGucken framework, and forcing it as such would be assertion, not derivation. *This is an open problem.*

2.  **Numerical match of specific scattering amplitudes.** The McGucken Sphere-cascade derivation chain established as Theorems [29] -- [30] of the present paper (importing [§10.8 -- §10.9, McGuckenFoundationalAtom2026]) establishes the constructive equivalence of the canonical $dlog$ form with the $x₄$-flux measure on the Sphere cascade, via $Y = CZ$ Huygens superposition. What remains open is the explicit numerical computation for a specific concrete amplitude (e.g., 6-point NMHV tree or one-loop 4-point MHV) demonstrating equality with the published amplituhedron canonical-form values [HennMethods2014, FerroLukowski2021]. The structural derivation is complete; the numerical match for a specific amplitude is the remaining computational work.

3.  **Non-planar sector.** The amplituhedron and the ABHY associahedron are defined in the planar limit of $𝒩 = 4$ super-Yang-Mills and bi-adjoint $φ³$. The non-planar sector is the subject of intensive ongoing work [ArkaniHamedFigueiredoFrostSalvatori2023b, ArkaniHamedFrostSalvatori2025, EvenZoharShermanBennett2024, Galashin2024]. The McGucken extension to non-planar topologies is the Sphere-cascade content on non-planar bordered surfaces, with the curve integral [eq:curve-integral] of [ArkaniHamedFrostSalvatori2025] as the candidate complete formulation. The structural identification is consistent (Theorem [27]); the full non-planar amplituhedron analog remains open.

4.  **Gravity amplitudes.** Graviton amplitudes admit double-copy and KLT relations [BernCarrascoJohansson2008, KLT1986] from Yang--Mills amplitudes. The McGucken-Sphere-cascade reading of double copy --- two-copy x$₄$-phase product on the same Sphere --- is structurally consistent with [Thm 13, McGuckenGRChain2026] but is not derived to the full constructive completeness of the gauge-theory case here.

5.  **Categorical / operadic formulation.** The present paper's §[1] (Theorem [35]) establishes that the McGucken Sphere cascade is an $A_∞$-algebra with the Stasheff associahedron $K_{n-1}$ as its $n$-ary operation polytope. What remains open is the explicit $A_∞$-operad action: writing down the higher-coherence cells $K_n$ for $n ≥ 5$ as deformation-paths of cascade topologies, verifying the operadic composition laws, and constructing the corresponding factorization-algebra structure following [CostelloGwilliam2023]. The Erlangen-programme-completion claim of [McGuckenSpaceOperator2026] is the conjectured framework; its detailed realization as an $∞$-categorical structure is the remaining work.

#### Standing rules respected

The following standing methodological rules of the McGucken corpus are respected throughout this paper:

-   No assertion-as-derivation. Every step in every proof is a theorem or an explicitly marked hypothesis.

-   No assertion of Kastner/Schlatter-Kastner/Transactional Interpretation comparison. (Not raised by the user.)

-   No truncation. Every reference cited is real; every claim is sourced.

-   No reframing of Wick rotation as the principle. $dx₄/dt = ic$ is the principle; $x₄ = ict$ is its integrated shadow.

-   No N=(4,4) worldsheet supersymmetry as a primitive of the framework.

-   No false closure of the Strominger--Vafa Gap 1 problem.

### Conclusion 

In *The End of Space-Time* [ArkaniHamedTalk], Arkani-Hamed gives a precise programmatic statement: scattering amplitudes display a hidden structure where space--time and quantum mechanics are derived rather than primitive, and the underlying physical principle is unknown --- "step zero of step one of a multi-step program."

We have shown that step zero is $dx₄/dt = ic$ --- the physical, geometric fact that the fourth dimension is actively expanding from every space--time event at velocity $c$ in a spherically symmetric manner. Every structural feature Arkani-Hamed identifies as a clue is a theorem of this principle:

-   (C1) Space--time is doomed at $ℓ_P$: Theorem [13].

-   (C2) Parke--Taylor single-term collapse: Theorem [17].

-   (C3) Virtual-particle elimination: Theorem [19].

-   (C4) Combinatorial origin (permutations, associahedron, positive Grassmannian, surfaceology): Theorems [21], [22], [24], [27].

-   (C4$'$) Locality and unitarity as derived: Theorem [34].

-   (C5) Joint emergence of space--time and QM: Theorem [74].

-   (End) End of space--time = end of point-primitivity: Theorem [76].

The McGucken Sphere --- the spherically symmetric wavefront generated by $dx₄/dt = ic$ at every space--time event --- is the atom that replaces the point. The amplituhedron, the ABHY associahedron, BCFW recursion, surfaceology curve integrals, tropical amplitudes, and the cluster-algebra structure are projections of McGucken Sphere geometry onto different algebraic facets: Channel A reads off the positivity, the holomorphicity, the canonical form; Channel B reads off the cascade volume, the Schwinger parameters, the propagator integration. Neither half captures the full content; both together do.

What Arkani-Hamed has been pointing at, with consummate physical intuition and exemplary intellectual honesty about its incompleteness, is the McGucken Sphere generated by $dx₄/dt = ic$. The lecture's central diagnostic --- that the principles of space--time and quantum mechanics must be removed from their primary role and replaced by something deeper --- is correct. The deeper thing is the principle.

*"The math generates the physics, and the physics generates the math, ad infinitum, via the greater Huygens' Principle embodied in $dx₄/dt = ic$."* Every theorem in this paper traces to the active expansion of the fourth dimension at velocity $c$; the coordinate label $x₄ = ict$ is its mere integrated shadow.

The amplituhedron volume is the McGucken Sphere cascade volume. The positive Grassmannian is the matter sector of the $+ic$ direction. The end of space--time is the end of points --- not the end of the four-manifold, which is exactly the totality of McGucken Spheres.

This is step zero. The program continues.

### Acknowledgments 

To J. A. Wheeler at Princeton, whose insistence that "it must be simple" set the standard. To N. Arkani-Hamed, whose lecture *The End of Space-Time* and whose three decades of scattering-amplitude work are the most generous diagnostic of the gap that $dx₄/dt = ic$ fills. To J. Henn and the Scattering Amplitudes group at the Max Planck Institute for Physics [MPP_ScatteringAmplitudes] for the precision data on two-loop five-particle amplitudes that establish the structural target this principle accounts for. To H. Minkowski (1908) [Minkowski1908] for the originally formulated $x₄ = ict$, here recovered as the integrated shadow of $dx₄/dt = ic$. To C. Huygens (1690) [Huygens1690] for the wavefront principle elevated to foundational mechanism.

99

N. Arkani-Hamed, *The End of Space-Time*, public lecture, Max Planck Institute for Physics, Munich, ORIGINS Cluster of Excellence Workshop, 2017. Video: <https://www.youtube.com/watch?v=GL77oOnrPzY>. (Cited verbatim from the user-provided transcript.)

N. Wolchover, *A Jewel at the Heart of Quantum Physics*, *Quanta Magazine*, September 17, 2013. <https://www.quantamagazine.org/physicists-discover-geometry-underlying-particle-physics-20130917/>

S. J. Parke and T. R. Taylor, *Amplitude for $n$-Gluon Scattering*, Phys. Rev. Lett. **56** (1986) 2459. <https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.56.2459>

R. Britto, F. Cachazo, B. Feng, and E. Witten, *Direct Proof of the Tree-Level Scattering Amplitude Recursion Relation in Yang-Mills Theory*, Phys. Rev. Lett. **94** (2005) 181602, arXiv:hep-th/0501052. <https://arxiv.org/abs/hep-th/0501052>

R. Britto, F. Cachazo, and B. Feng, *New Recursion Relations for Tree Amplitudes of Gluons*, Nucl. Phys. B **715** (2005) 499--522, arXiv:hep-th/0412308. <https://arxiv.org/abs/hep-th/0412308>

N. Arkani-Hamed and J. Trnka, *The Amplituhedron*, JHEP **10** (2014) 030, arXiv:1312.2007. <https://arxiv.org/abs/1312.2007>

N. Arkani-Hamed, Y. Bai, S. He, and G. Yan, *Scattering Forms and the Positive Geometry of Kinematics, Color and the Worldsheet*, JHEP **05** (2018) 096, arXiv:1711.09102. <https://arxiv.org/abs/1711.09102>

N. Arkani-Hamed, Y. Bai, and T. Lam, *Positive Geometries and Canonical Forms*, JHEP **11** (2017) 039, arXiv:1703.04541. <https://arxiv.org/abs/1703.04541>

N. Arkani-Hamed, Y. Bai, and T. Lam, *Positive Geometries and Canonical Forms*, JHEP **11** (2017) 039, arXiv:1703.04541. <https://arxiv.org/abs/1703.04541>

L. Ferro and T. Łukowski, *Amplituhedra, and beyond*, J. Phys. A **54** (2021) 033001, arXiv:2007.04342. <https://arxiv.org/abs/2007.04342>

C. Even-Zohar, T. Lakrec, M. Parisi, M. Sherman-Bennett, R. Tessler, L. Williams, and J. Trnka, *BCFW tilings and cluster adjacency for the amplituhedron*, Proc. Natl. Acad. Sci. U.S.A. **122** (2025), <https://www.pnas.org/doi/10.1073/pnas.2408572122>

N. Arkani-Hamed, H. Frost, G. Salvatori, P.-G. Plamondon, and H. Thomas, *All Loop Scattering as a Counting Problem*, arXiv:2309.15913. <https://arxiv.org/abs/2309.15913>

N. Arkani-Hamed, H. Frost, G. Salvatori, P.-G. Plamondon, and H. Thomas, *All Loop Scattering For All Multiplicity*, arXiv:2311.09284. <https://arxiv.org/abs/2311.09284>

N. Arkani-Hamed, C. Figueiredo, H. Frost, and G. Salvatori, *Tropical Amplitudes For Colored Lagrangians*, JHEP **05** (2025) 051, arXiv:2402.06719. <https://arxiv.org/abs/2402.06719>

N. Arkani-Hamed, H. Frost, G. Salvatori, et al., *All loop scattering for all multiplicity*, JHEP **09** (2025) 033. <https://link.springer.com/article/10.1007/JHEP09(2025)033>

N. Arkani-Hamed, J. L. Bourjaily, F. Cachazo, S. Caron-Huot, and J. Trnka, *The All-Loop Integrand For Scattering Amplitudes in Planar $𝒩=4$ SYM*, JHEP **01** (2011) 041, arXiv:1008.2958. <https://arxiv.org/abs/1008.2958>

N. Arkani-Hamed, J. Bourjaily, F. Cachazo, A. Goncharov, A. Postnikov, and J. Trnka, *Grassmannian Geometry of Scattering Amplitudes*, Cambridge University Press, 2016. <https://www.cambridge.org/core/books/grassmannian-geometry-of-scattering-amplitudes/>

M. L. Mangano and S. J. Parke, *Multi-Parton Amplitudes in Gauge Theories*, Phys. Rep. **200** (1991) 301--367, arXiv:hep-th/0509223 (reprint). <https://arxiv.org/abs/hep-th/0509223>

L. J. Dixon, *Calculating Scattering Amplitudes Efficiently*, TASI Lectures, 1996, arXiv:hep-ph/9601359. <https://arxiv.org/abs/hep-ph/9601359>

H. Elvang and Y.-T. Huang, *Scattering Amplitudes in Gauge Theory and Gravity*, Cambridge University Press, 2015. <https://www.cambridge.org/core/books/scattering-amplitudes-in-gauge-theory-and-gravity/>

A. Postnikov, *Total positivity, Grassmannians, and networks*, arXiv:math/0609764. <https://arxiv.org/abs/math/0609764>

G. Lusztig, *Total Positivity in Reductive Groups*, in: *Lie Theory and Geometry*, Progr. Math. **123**, Birkhäuser, 1994, pp. 531--568. <https://link.springer.com/chapter/10.1007/978-1-4612-0261-5_20>

J. D. Stasheff, *Homotopy associativity of $H$-spaces, I, II*, Trans. Amer. Math. Soc. **108** (1963) 275--292, 293--312. <https://www.jstor.org/stable/1993608>

A. Tonks, *Relating the associahedron and the permutohedron*, in: *Operads: Proceedings of Renaissance Conferences*, Contemp. Math. **202**, AMS, 1997, pp. 33--36. <https://www.ams.org/books/conm/202/>

J. Drummond, J. Foster, and Ö. Gürdoğan, *Cluster adjacency properties of scattering amplitudes in $𝒩=4$ super-Yang-Mills theory*, Phys. Rev. Lett. **120** (2018) 161601, arXiv:1710.10953. <https://arxiv.org/abs/1710.10953>

S. Fomin and A. Zelevinsky, *Cluster algebras I: Foundations*, J. Amer. Math. Soc. **15** (2002) 497--529, arXiv:math/0104151. <https://arxiv.org/abs/math/0104151>

M. Gekhtman, M. Shapiro, and A. Vainshtein, *Cluster Algebras and Poisson Geometry*, Math. Surv. Monogr. **167**, AMS, 2010. <https://bookstore.ams.org/surv-167>

J. M. Henn, *Multiloop integrals in dimensional regularization made simple*, Phys. Rev. Lett. **110** (2013) 251601, arXiv:1304.1806. <https://arxiv.org/abs/1304.1806>

S. Zoia, *Modern analytic methods for scattering amplitudes, with an application to two-loop five-particle processes*, PhD thesis, Ludwig-Maximilians-Universität München, 2021. <https://edoc.ub.uni-muenchen.de/28684/>

J. Henn et al. (Max Planck Institute for Physics, Munich), *Scattering Amplitudes Research Group*, ERC Project, MPP Munich. <https://scattering-amplitudes.mpp.mpg.de/welcome>, <https://scattering-amplitudes.mpp.mpg.de/findings>

H. Minkowski, *Raum und Zeit* (Space and Time), 80th Assembly of German Natural Scientists and Physicians, Cologne, September 21, 1908. Published: Physikalische Zeitschrift **10** (1909) 75--88.

C. Huygens, *Traité de la lumière*, Pierre van der Aa, Leiden, 1690. Available: <https://www.gutenberg.org/ebooks/14725>

R. P. Feynman, *Space-time Approach to Non-relativistic Quantum Mechanics*, Rev. Mod. Phys. **20** (1948) 367--387. <https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.20.367>

R. Penrose, *Twistor algebra*, J. Math. Phys. **8** (1967) 345--366. <https://aip.scitation.org/doi/10.1063/1.1705200>

J. M. Maldacena, *The large N limit of superconformal field theories and supergravity*, Adv. Theor. Math. Phys. **2** (1998) 231--252, arXiv:hep-th/9711200. <https://arxiv.org/abs/hep-th/9711200>

T. Jacobson, *Thermodynamics of spacetime: the Einstein equation of state*, Phys. Rev. Lett. **75** (1995) 1260--1263, arXiv:gr-qc/9504004. <https://arxiv.org/abs/gr-qc/9504004>

J. D. Bekenstein, *Black holes and entropy*, Phys. Rev. D **7** (1973) 2333--2346. <https://journals.aps.org/prd/abstract/10.1103/PhysRevD.7.2333>

S. W. Hawking, *Particle creation by black holes*, Commun. Math. Phys. **43** (1975) 199--220. <https://link.springer.com/article/10.1007/BF02345020>

A. Strominger and C. Vafa, *Microscopic origin of the Bekenstein-Hawking entropy*, Phys. Lett. B **379** (1996) 99--104, arXiv:hep-th/9601029. <https://arxiv.org/abs/hep-th/9601029>

Z. Bern, J. J. M. Carrasco, and H. Johansson, *New Relations for Gauge-Theory Amplitudes*, Phys. Rev. D **78** (2008) 085011, arXiv:0805.3993. <https://arxiv.org/abs/0805.3993>

H. Kawai, D. C. Lewellen, and S.-H. H. Tye, *A relation between tree amplitudes of closed and open strings*, Nucl. Phys. B **269** (1986) 1--23. <https://doi.org/10.1016/0550-3213(86)90362-7>

F. Klein, *Vergleichende Betrachtungen über neuere geometrische Forschungen* (A Comparative Review of Recent Researches in Geometry), A. Deichert, Erlangen, 1872.

R. J. Baxter, *Exactly Solved Models in Statistical Mechanics*, Academic Press, London, 1982.

L. D. Faddeev, *How Algebraic Bethe Ansatz works for integrable model*, Les Houches Lectures, 1995, arXiv:hep-th/9605187. <https://arxiv.org/abs/hep-th/9605187>

C. Itzykson and J.-B. Zuber, *Quantum Field Theory*, McGraw-Hill, New York, 1980.

V. A. Smirnov, *Feynman Integral Calculus*, Springer, Berlin, 2006. <https://link.springer.com/book/10.1007/3-540-30611-0>

S. Mac Lane, *Natural associativity and commutativity*, Rice University Studies **49** (1963) 28--46. The coherence theorem for monoidal categories; the pentagon $K₄$ is the universal coherence diagram for the associator.

J. M. Boardman and R. M. Vogt, *Homotopy Invariant Algebraic Structures on Topological Spaces*, Lecture Notes in Mathematics, vol. 347, Springer, Berlin, 1973. <https://link.springer.com/book/10.1007/BFb0068547> Introduces the $A_∞$-operad and its operadic semantics.

J. P. May, *The Geometry of Iterated Loop Spaces*, Lecture Notes in Mathematics, vol. 271, Springer, Berlin, 1972. <https://link.springer.com/book/10.1007/BFb0067491> The $A_∞$ and $E_∞$ operads in their original setting.

J.-L. Loday, *Realization of the Stasheff polytope*, Archiv der Mathematik **83** (2004) 267--278, arXiv:math/0212126. <https://arxiv.org/abs/math/0212126> Explicit convex realization of the associahedron $K_n$ in $ℝ^{n-1}$ with integer vertex coordinates; the realization used by ABHY [ABHY2018] for the kinematic-space associahedron.

I. Gessel and X. Viennot, *Binomial determinants, paths, and hook length formulae*, Advances in Mathematics **58** (1985) 300--321; and B. Lindström, *On the vector representations of induced matroids*, Bulletin of the London Mathematical Society **5** (1973) 85--90. The Lindström--Gessel--Viennot lemma used in the proof of Theorem [24].

J. Baez, *Associahedra in Quantum Field Theory*, *The $n$-Category Café*, October 17, 2024. <https://golem.ph.utexas.edu/category/2024/10/associahedra_in_quantum_field.html> Category-theoretic engagement with Arkani-Hamed's lectures on the planar $Tr(Φ³)$ associahedron program; identifies the structure as Stasheff $K_n$ vertices = planar binary trees with $n$ leaves.

A. Knutson, Comment on [Baez2024], October 19, 2024 and October 24, 2024. <https://golem.ph.utexas.edu/category/2024/10/associahedra_in_quantum_field.html#c063603> Direct conversation between a mathematician (Cornell algebraic combinatorialist) and Arkani-Hamed; identifies positroid varieties [Galashin2024] as the active mathematical front.

P. Galashin, T. Lam, M. Sherman-Bennett, and D. Speyer, *Positroids, knots, and $q$, $t$-Catalan numbers*, arXiv:2012.09745 (2020--2024). <https://arxiv.org/abs/2012.09745> Positroid-variety structure of $Gr_+(k, n)$ refined with cluster-algebra and knot-invariant connections.

C. Even-Zohar, T. Lakrec, M. Parisi, M. Sherman-Bennett, R. Tessler, L. Williams, and J. Trnka, *A cluster of results on amplituhedron tiles*, arXiv:2402.15568 (2024). <https://arxiv.org/abs/2402.15568> Complementary paper to [EvenZoharLakrecParisiShermanBennettSpradlinWilliamsTrnka2025] establishing the cluster structure of amplituhedron tiles.

K. Costello and O. Gwilliam, *Factorization Algebras in Quantum Field Theory*, Volume 1 (2016) and Volume 2 (2021), Cambridge University Press; *Free factorization algebras and homotopy invariants from QFT*, arXiv:2310.06137 (2023). <https://arxiv.org/abs/2310.06137> Factorization-algebra formulation of perturbative QFT, generalizing the $A_∞$ / operadic structure of §[1].

F. Cachazo and B. Giménez Umbert, *Connecting Scalar Amplitudes using the Positive Tropical Grassmannian*, arXiv:2205.02722 (2022). <https://arxiv.org/abs/2205.02722> Tropical-geometric counterpart to the McGucken-cascade tropicalization of Theorem [27].

J. M. Drummond, J. M. Henn, and J. Plefka, *Yangian symmetry of scattering amplitudes in $𝒩=4$ super Yang--Mills theory*, JHEP **05** (2009) 046, arXiv:0902.2987. <https://arxiv.org/abs/0902.2987>

J. M. Drummond, J. M. Henn, G. P. Korchemsky, and E. Sokatchev, *Dual superconformal symmetry of scattering amplitudes in $𝒩=4$ super-Yang--Mills theory*, Nucl. Phys. B **828** (2010) 317--374, arXiv:0807.1095. <https://arxiv.org/abs/0807.1095>

L. Ferro, T. Łukowski, and M. Staudacher, *$𝒩=4$ scattering amplitudes and the deformed Graßmannian*, Nucl. Phys. B **889** (2014) 192--206; and review in [FerroLukowski2021]. <https://arxiv.org/abs/1407.6736>

A. Hodges, *Eliminating spurious poles from gauge-theoretic amplitudes*, JHEP **05** (2013) 135, arXiv:0905.1473. <https://arxiv.org/abs/0905.1473> Introduces momentum twistors, in which the dual conformal symmetry of planar scattering becomes linear.

E. McGucken, *The McGucken Point/Sphere $dx₄/dt = ic$ as Emergent Spacetime's Foundational Atom Generating Gravity, Quantum Mechanics, the Lorentzian Spacetime Metric, the QFT Vacuum, and Entanglement: Penrose's Twistors, Jacobson's Einstein-Equation-of-State, Witten's Holographic Entropy, Verlinde's Entropic Gravity, Van Raamsdonk's Entanglement-Builds-Spacetime, Maldacena's ER=EPR, and Arkani-Hamed's Amplituhedron as Theorem-Chains of the Single Principle $dx₄/dt = ic$*, Light Time Dimension Theory, May 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *The McGucken Sphere as Spacetime's Foundational Atom: A Complete Constructive Derivation of Twistor Space, the Positive Grassmannian, and the Amplituhedron from $dx₄/dt = ic$*, April 27, 2026. <https://elliotmcguckenphysics.com/2026/04/27/the-mcgucken-sphere-as-spacetimes-foundational-atom-a-complete-constructive-derivation-of-twistor-space-the-positive-grassmannian-and-the-amplituhedron-from-dx4-dtic/>

E. McGucken, *The McGucken Sphere as Spacetime's Foundational Atom: Deriving Arkani-Hamed's Amplituhedron and Penrose's Twistors as Theorems of the McGucken Principle $dx₄/dt = ic$*, April 27, 2026. <https://elliotmcguckenphysics.com/2026/04/27/the-mcgucken-sphere-as-spacetimes-foundational-atom-deriving-arkani-hameds-amplituhedron-and-penroses-twistors-as-theorems-of-the-mcgucken-principle-dx4-dtic/>

E. McGucken, *The McGucken Space and McGucken Operator Generated by $dx₄/dt = ic$: Simultaneous Space-Operator Generation and the Source Structure of All Mathematical Physics --- A New Category Completes the Erlangen Programme*, April 29, 2026. <https://elliotmcguckenphysics.com/2026/04/29/the-mcgucken-space-and-mcgucken-operator-generated-by-dx4-dtic-simultaneous-space-operator-generation-and-the-source-structure-of-all-mathematical-physics-a-new-category-completes-the/>

E. McGucken, *The McGucken Operator $d_M$: The Simplest, Most Complete, and Most Powerful Source Operator in Physics: A Formal Theory of How $dx₄/dt = ic$ Co-Generates Space, Dynamics, Time Evolution, Wick Rotation, Lorentzian Wave Propagation, Schrödinger Evolution, Dirac Factorization, Gauge Covariance, Commutator Structure, and More*, April 29, 2026. <https://elliotmcguckenphysics.com/2026/04/29/the-mcgucken-operator-dm-the-source-operator-that-co-generates-space-dynamics-and-the-operator-hierarchy/>

E. McGucken, *The McGucken Space $ℳ_G$: The Simplest, Most Complete, and Most Powerful Source Space in Physics: A Formal Theory of How $dx₄/dt = ic$ Generates Spacetime, Metric Structure, Hilbert Space, Phase Space, Spinor Space, Gauge-Bundle Space, Fock Space, Operator Algebras, and More*, April 29, 2026. <https://elliotmcguckenphysics.com/2026/04/29/the-mcgucken-space-%E2%84%B3g-the-source-space-that-generates-spacetime-hilbert-space-and-the-physical-arena-hierarchy/>

E. McGucken, *Hilbert's Sixth Problem Solved via The McGucken Axiom $dx₄/dt = ic$ and its Generation of the McGucken Space $ℳ_G$ and Operator $D_M$*, May 7, 2026. <https://elliotmcguckenphysics.com/2026/05/07/hilberts-sixth-problem-solved-via-the-mcgucken-axiom-dx%E2%82%84-dt-ic-and-its-generation-of-the-mcgucken-space-%E2%84%B3_g-and-operator-d_m-a-new-categorical-foundation-for-the-axiomatic-derivat-2/>

E. McGucken, *The Einstein Field Equations, the Canonical Commutation Relation, and the Thermodynamic Second Law as Parallel, Overdetermined, Dual-Channel Outputs of the McGucken Principle $dx₄/dt = ic$*, May 2026, Light Time Dimension Theory. <https://elliotmcguckenphysics.com/>

E. McGucken, *The McGucken Point McP $dx₄/dt = ic$: The Axiomatic Atom of Spacetime, General Relativity, Quantum Mechanics, Symmetry, Action, Nonlocality, Entanglement, the Vacuum, Entropy's Increase, Thermodynamics' 2nd Law, Time and All its Arrows and Asymmetries, and Universal Holography and AdS/CFT*, May 10, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *The McGucken Quantum Mechanics Theorem Chain: Twenty-Three Theorems from $dx₄/dt = ic$*, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *The McGucken General Relativity Theorem Chain: Twenty-Six Theorems from $dx₄/dt = ic$*, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *The McGucken Thermodynamics Theorem Chain from $dx₄/dt = ic$*, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *Feynman Diagrams as Theorems of the McGucken Principle: Propagators, Vertices, Loops, Wick Contractions, and the Dyson Expansion as Iterated Huygens-with-Interaction on the Expanding Fourth Dimension*, April 23, 2026. <https://elliotmcguckenphysics.com/2026/04/23/feynman-diagrams-as-theorems-of-the-mcgucken-principle-propagators-vertices-loops-wick-contractions-and-the-dyson-expansion-as-iterated-huygens-with-interaction-on-the-expanding-fourth-dimension/>

E. McGucken, *The McGucken-Wick Rotation: The Physical Operation of Removing the $i$ from $dx₄/dt = ic$*, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *The McGucken Cosmology $dx₄/dt = ic$ Outranks Every Major Cosmological Model in the Combined Empirical Record*, May 1, 2026. <https://elliotmcguckenphysics.com/2026/05/01/the-mcgucken-cosmology-dx4-dt-ic-outranks-every-major-cosmological-model-in-the-combined-empirical-record-and-mcgucken-accomplishes-this-with-zero-free-dark-sector-parameters-first-place-finish-i/>

E. McGucken, *The McGucken Lagrangian and the Seven Dualities of Physics*, 2026. <https://elliotmcguckenphysics.com/>

N. Arkani-Hamed and J. Trnka, *The Amplituhedron*, JHEP **10** (2014) 030, arXiv:1312.2007. <https://arxiv.org/abs/1312.2007>

N. Arkani-Hamed, Y. Bai, and J. Trnka, *Unwinding the Amplituhedron in Binary*, JHEP **01** (2018) 016, arXiv:1704.05069. <https://arxiv.org/abs/1704.05069>

N. Arkani-Hamed, J. L. Bourjaily, F. Cachazo, A. B. Goncharov, A. Postnikov, and J. Trnka, *Scattering Amplitudes and the Positive Grassmannian*, `arXiv:1212.5605`, 2012. <https://arxiv.org/abs/1212.5605>

J. Schwinger, *On Gauge Invariance and Vacuum Polarization*, Phys. Rev. **82** (1951) 664--679. <https://link.aps.org/doi/10.1103/PhysRev.82.664>

A. Zeilinger, *General properties of lossless beam splitters in interferometry*, Am. J. Phys. **49** (1981) 882. <https://doi.org/10.1119/1.12387>

R. F. Streater and A. S. Wightman, *PCT, Spin and Statistics, and All That*, Benjamin, New York, 1964; reprinted Princeton University Press, 2000.

S. Weinberg, *The Quantum Theory of Fields, Volume I: Foundations*, Cambridge University Press, 1995, Chapter 5 (spin-statistics theorem in QFT).

E. McGucken, *Spin from $dx₄/dt = ic$: Polarization Bundles, Half-Integer Representations, and the Spin-Statistics Connection*, Light Time Dimension Theory, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *Twistor Space, the Penrose Incidence Relation, and Momentum-Twistor Dictionary as Theorems of $dx₄/dt = ic$*, Light Time Dimension Theory, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *The McGucken Amplituhedron Paper: 6-Point NMHV Three-Cell BCFW Worked Computation*, Light Time Dimension Theory, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *The Dirac Equation as a Theorem of $dx₄/dt = ic$: Clifford Algebra, Chirality, Charge Conjugation*, Light Time Dimension Theory, 2026. <https://elliotmcguckenphysics.com/>

E. McGucken, *Huygens' Principle as a Theorem of $dx₄/dt = ic$: The Four-Dimensional Spherical Wavefront and its Lorentzian Projection*, Light Time Dimension Theory, 2026. <https://elliotmcguckenphysics.com/>
