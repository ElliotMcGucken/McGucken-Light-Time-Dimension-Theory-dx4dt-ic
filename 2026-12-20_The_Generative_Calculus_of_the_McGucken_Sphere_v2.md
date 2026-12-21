---
title: The Generative Calculus of the McGucken Sphere
subtitle: How much of the mathematical architecture of physics is implicit in one expanding wavefront?
date: 20 December 2026
---

**The physical starting point.** The McGucken Principle states that the fourth dimension advances at $dx_4/dt=ic$ from every event as a spherically symmetric wavefront whose wavelength sets the action $h$ and whose volume defines relativity's null sphere and quantum mechanics' nonlocality [T, 2647, Q, 10968–11029].

A crest leaves an event. Where can it go? What phase does it carry? If it reaches a second event, which information passes to the next crest? Those three questions organize this paper.

**Abstract.** In a calibrated local frame the sphere determines a cone, a normalized angular integral and a phase scale. We derive a common calculation for propagation, measurement and transport. A retained direction generates reversible translation. A fresh direction at each step generates a random flight. If two coherent alternatives impress different phases on the same angular record, the characteristic function of that flight becomes their interference amplitude. For a pure balanced pair this one amplitude determines the Schmidt weights, the reduced entropy and the largest attainable two-qubit Bell expression. A small curved cut supplies a further test. Its area-weighted angular covariance encodes the trace-free spatial Ricci tensor, giving a definite correction to the same amplitude. We specify the sampling and coherence assumptions under which these are predictions of one model.

**Principal result.** For one uniformly sampled displacement $Y=Rn$, two matched phase alternatives separated by wave vector $q$, and unrestricted binary measurements on the two resulting Schmidt spaces,
$$
\boxed{\quad
\mathbb E e^{i q\cdot Y}=\frac{\sin(R|q|)}{R|q|},\qquad
\mathcal V^2+\frac{\mathcal B_{\max}^2}{4}=2 .
\quad}
$$
Here $\mathcal V$ is ideal fringe visibility and $\mathcal B_{\max}$ is the optimized Clauser–Horne–Shimony–Holt (CHSH) expression. The second equality requires a pure joint state. Losing access to the direction can erase the fringe even for a separable mixture. A control experiment below separates these possibilities.

**Scope.** This is a new synthesis of the three theorem chains and the Sphere Operator calculations. The contribution claimed is the explicit connection of their observables under common conditions. The constituent mathematical results have established precedents. The construction yields a test of a physical model and does not by itself establish a unique fundamental theory.

**Figure 1.** The first zero of $\mathcal V$ occurs at $R|q|=\pi$. The normalized Bell excess $(\mathcal B_{\max}-2)/(2\sqrt2-2)$ then reaches one in the pure model. Complete dephasing in the direction Schmidt basis leaves the fringe unchanged and removes all Bell excess. Section 6 specifies both controls.

# Version 2. One front and two ways of sampling it {.unnumbered}

**Start with two small detectors.** The first subtends a fixed solid angle at the emitter. The second covers a fixed physical area on the expanding sphere. In flat space these sample the same normalized distribution. In a gravitational field they generally disagree. The difference is the information about focusing that survives in the comparison.

Take the full statement [T, 2647] together with [Q, Postulate 4.1 and Remark 4.2]. The advance is invariant, isotropic at the apex, future oriented, Lorentz consistent and available at every event. The wavefront has wavelength, frequency, phase and action $h$ per cycle. Its null surface and enclosed domain have the common relativistic and quantum significance posited in the programme. Each secondary apex can repeat the process. A theory of the readings must specify whether the experiment counts emitted directions, samples physical area, or compares the two amplitudes coherently.

**Main result of this edition.** Let $\mu$ be the normalized emission law and $p_r$ the normalized physical-area law pulled back to the initial directions at affine radius $r$. Let $b_i=R_{0i}$ and let $Q$ be the trace-free spatial part of Ricci in the calibrated source frame. In the smooth small-cut regime of §9, the same two laws determine both a relative entropy and a maximal matched-phase contrast $\mathcal V_*$,
$$
\boxed{\displaystyle
D(p_r\Vert\mu)
=2(1-\mathcal V_*^2)+O(r^6)
=r^4\left(\frac{|b|^2}{54}+\frac{\operatorname{tr}Q^2}{540}\right)+O(r^5).
}
$$
The contrast is for the two normalized profiles with phases aligned, not the phase scan of Figure 1. The entropy is the distinguishability of two angular distributions, in nats. It is neither the entire entropy of the radiation nor the entropy of a black hole. The calculation in §§29–31 gives a physical meaning to the coefficient and an independent test using angular moments. Both quantities vanish if the focusing is angularly uniform.

**Reading order.** Sections 1–25 preserve the first edition. Sections 26–28 return to the quantum assumptions, §§29–31 derive the comparison above, §§32–33 test the angular and temporal statistics, and §§34–35 examine dynamics and gravitational normalization. Section 36 records what remains. The earlier conclusions retain their original scope. In particular a coherent preparation or a reset is never inferred merely because the geometry permits it.

# Reading the full edition {.unnumbered}

**What is being tested.** How far can one travel from a physical crest without making an independent decision about what the crest carries, how a new emitter responds, or how an apparatus samples it? We use the complete statement in [T, 2647] and the physical specification in [Q, Postulate 4.1 and Remark 4.2]. This includes the invariant advance, isotropy, positive orientation, Lorentz consistency, every-event validity, wavelength, phase and action. The analysis retains the programme's identification of the common nonlocal domain. It asks what quantitative correlations that domain can carry.

**Three experiments organize the argument.** First follow a single crest with a phase reference. Next let every point of one crest source a second. Finally let an apparatus record the outgoing direction. What remains accessible after each operation decides which mathematical law is appropriate.

| Question on the front | Main calculation | Proof and control |
|---|---|---|
| What fixes distance, phase and the causal boundary? | §§1–3 | §§14–15 |
| Can two paths generate the same angular function as a flight? | §§4–6 | §§15–18 |
| What separates conservation from increasing positional entropy? | §§7–8 | §§19–20 |
| Which part of gravity enters the fringe? | §§9–11 | §§21–22 |
| Where do action, quantum dynamics and registration enter? | §§4, 12 | §§16–18, 23 |
| What physical input has actually been saved? | §13 | §§24–25 and the audit |

**Proof convention.** In the geometric channel we work with a moving apex, a cut, an aperture, a ray or a clock. In the algebraic channel we work with phases, translation, operator products and correlations. Where both arguments require the same preparation, the same constitutive law or the same tensor-product structure, we say so. A proof of an upper bound followed by an example attaining it constitutes one complete proof. A second notation for one expectation does not create another physical derivation.

**Status of the prior edition.** The opening synthesis and its thirteen numbered sections are preserved. The second part adds the source-based derivations, replaces a programmable phase in one concrete geometry by a consequence of translating the apex, and extends the curvature calculation beyond infinitesimal phase. Earlier companion work remains available separately. The register records what these extensions establish and what is still conditional.

# What the front determines

Apex $p$, elapsed time $t>0$, boundary $x=x_p+ct\,n$, $|n|=1$. The directions belong to $S^2$. The ball $|x-x_p|\le ct$ is the region swept out through that time in a flat local description. The spacetime history of the boundary is a null cone. Two distinct points on the same cut have spacelike separation $ct|n-m|$, even though both are null-related to $p$. That is the geometric setting in which the programme locates a common nonlocal amplitude [Q, 30938–30962]. A signal between those two points is a different question.

## Calibration and the two channels

**Geometry.** In a tangent frame write $x^0=ct$. Require a symmetric bilinear form $g$ with the prescribed null directions $(1,n)$. Then
$$
g_{00}+2g_{0i}n_i+g_{ij}n_i n_j=0 .
$$
Opposite directions kill the mixed terms. Coordinate axes determine all three diagonal entries and sums of two unit axes divided by $\sqrt2$ kill the off-diagonal entries. Thus $g=a\,\mathrm{diag}(-1,1,1,1)$ with $a>0$ for the chosen signature. The cone fixes the conformal class within the quadratic ansatz. Calibrating a rest clock fixes $a$. Linear maps preserving this calibrated form with chosen spatial and future orientations comprise $SO^+(1,3)$. Cone preservation alone also permits dilations. Nothing in the calculation assumes a global inertial frame.

**Phase.** The duration of one wavelength is $\lambda/c$. With the programme's identification of energy and momentum as temporal and spatial phase gradients in action units, the phase $\varphi=k\cdot x-\omega t$ gives
$$
E=\hbar\omega=h c/\lambda,\qquad p=\hbar k,\qquad E^2=c^2|p|^2 .
$$
The phase covector annihilates the outgoing ray tangent since $k\cdot cn=\omega$ along its direction. Its norm for the inverse metric is zero. Conversely a future massless momentum supplies that phase by integration in a flat patch. A Compton clock uses the distinct proper-time phase $-mc^2\tau/\hbar$. The wavelength clause sets units for both calculations. The claim that a massive body carries this clock and the rule for comparing phases under transport are used explicitly.

## What symmetry supplies

Let $\mu$ be a rotation-invariant probability on the cut. Each cap $\{n:n\cdot a>u\}$ has a mass independent of the unit axis $a$. Average over $a$ with ordinary normalized area. For each fixed $n$, polar integration gives $(1-u)/2$ for $-1\le u\le1$. Interchanging integrations thus gives the same cap probability for $\mu$. Every one-dimensional projection agrees with normalized area, hence so does the characteristic function in every direction. Uniqueness of Fourier transforms of finite measures proves $\mu=d\Omega/(4\pi)$. This derives the relevant Haar quotient without assuming a detector is unbiased. It is invariant in the local source frame. A boost changes the angular distribution through aberration.

# From a movable apex to conservation and averaging

Suppose the local flat rule is the same at each apex and retains its direction label along a straight generator. A scalar profile is tested by
$$
M_R f(x)=\int f(x+Rn)\,d\mu(n).
$$
The map averages boundary values. Its extension to amplitudes uses linear superposition. Its use on densities instead describes a positive transport law. This choice of what is transported matters throughout.

## A calculation before the direction is forgotten

On $\mathcal K=L^2(\mathbb R^3\times S^2,dx\,d\mu)$ put $V_R F(x,n)=F(x+Rn,n)$. Let $Ef(x,n)=f(x)$, so $E^*$ averages directions, and $P=EE^*$ projects onto direction-independent data. Translation of the integration variable gives $V_R^*=V_{-R}$ and $V_RV_S=V_{R+S}$. Consequently
$$
M_R=E^*V_R E,\qquad
\|f\|^2-\|M_R f\|^2=\|(I-P)V_R Ef\|^2 .
$$
This is orthogonal decomposition of a vector of unchanged norm. At fixed $x$ the integrand of the loss is the variance over directions. Equivalently the loss is
$$
\frac12\int d\mu(n)d\mu(m)\int dx\,|f(x+Rn)-f(x+Rm)|^2 .
$$
Expanding the square proves the second representation. The inverse $V_{-R}$ is a mathematical inverse on retained data. Its existence does not require a second, physically contracting fourth dimension.

## The same result in phase variables

Use the unitary spatial Fourier transform with negative exponential. Then $V_R$ acts by $e^{iRk\cdot n}$. Strong continuity follows from dominated convergence. Its self-adjoint generator in the convention $V_R=e^{iRA}$ is multiplication by $k\cdot n$ on the maximal square-integrability domain. Differentiating there is justified by $|e^{iu}-1|\le |u|$. Stone's theorem [S] gives the general correspondence, while this generator is available directly. Projecting yields
$$
\chi_R(k)=\tfrac12\int_{-1}^1 e^{iR|k|u}du=\mathrm{sinc}(R|k|),
\qquad
\|f\|^2-\|M_R f\|^2=\int(1-|\chi_R(k)|^2)|\hat f(k)|^2dk .
$$
Take $\mathrm{sinc}(0)=1$. This fixes the entire multiplier from the sphere. No damping constant is introduced. Since $|\chi_R(k)|<1$ for $R|k|>0$, the loss is strict for nonzero square-integrable fields at positive radius.

The quantities $\int a(k,n)|\hat F|^2dk\,d\mu$ are conserved by the retained motion for every integrable weight in this formula. In particular spatial momentum moments are conserved when finite. A general Noether theorem for interacting matter also requires the relevant action to be invariant. A moving apex defines candidate translations. It does not make every external potential translation invariant.

# Secondary fronts, interior support and the wave equation

A point reached by a front can itself source a front [Q, 32301 and 32722]. This reciprocal generation raises a concrete question. Does the new front preserve the old direction, redistribute it, or superpose the contributions with phase? Every-event sourcing permits all three operations. They are experimentally different.

## Two exact radius laws

For $R,S>0$ keeping the label gives $E^*V_RV_SE=M_{R+S}$. Inserting $P$ instead gives $M_RM_S$. For independent uniform $n,m$, $r^2=|Rn+Sm|^2=R^2+S^2+2RSu$ with $u=n\cdot m$ uniform on $[-1,1]$. Rotational symmetry fixes the conditional direction at nonzero $r$. Changing variables proves
$$
M_RM_S f=\int_{|R-S|}^{R+S}\frac{r}{2RS}M_r f\,dr.
$$
The phase proof multiplies two sinc functions. Integrating $r\,\mathrm{sinc}(r|k|)/(2RS)$ gives the difference of the two endpoint cosines divided by $2RS|k|^2$, exactly their product by the cosine addition law. Continuity covers $k=0$. For equal radii the spatial density is $1/(8\pi R^2 r)$ inside $2R$. Its apparent central singularity is integrable. The resulting interior law is different from uniform volume, whose radial density would be proportional to $r^2$. This is one precise way the boundary generates access to the interior. It is not a derivation of a Bell correlation.

## Why a front average alone is not the free wave

For smooth compactly supported $f$, the divergence theorem on the ball gives
$$
4\pi R^2\partial_R M_R f=\int_{|y|\le R}\Delta f(x+y)\,dy,
\qquad
\partial_R^2(RM_R f)=R M_R\Delta f.
$$
The second equality follows by differentiating the first and dividing by $4\pi R$. Hence $U_t f=t M_{ct}f$ solves the scalar wave equation with zero displacement and velocity $f$. Smoothness and angular symmetry give $M_{ct}f=f+O(t^2)$ near zero. Thus $u=\partial_t U_t f+U_t g$ has displacement $f$ and velocity $g$. Equivalently $\widehat U_t=\sin(ct|k|)/(c|k|)$ as a multiplier, giving both terms of the unique Fourier oscillator solution. Energy conservation follows by integrating $u_t(u_{tt}-c^2\Delta u)$ over space for real data with vanishing boundary terms.

The radial factor and derivative are responsible for the sharp three-dimensional propagation in this problem. Unweighted iteration instead fills a volume. Curved backgrounds or additional potential terms can introduce tails. The physical gain is a precise choice of operation determined by the desired initial data, rather than an identification of every secondary-front sum with wave propagation.

# A common calculation for a flight and an entangled pair

**The physical arrangement.** Resolve an outgoing front into orthogonal direction modes. Let $p(dn)$ be its normalized angular intensity, initially $d\mu$. Permit an aperture or a curved cut to change $p$. The recorded displacement is $Y=Rn$. Two orthogonal alternatives $|0\rangle,|1\rangle$ are prepared coherently with equal amplitude. They impress phases $k_0\cdot Y,k_1\cdot Y$ on the same angular field. A phase plate or a controlled translation realizes this coupling in a model. Its phase difference is $q\cdot Y$ with $q=k_1-k_0=\Delta p_{\mathrm{mech}}/\hbar$. This is a specified interaction. A freely propagating radial wave alone need not acquire this relative phase.

## The matching identity

In $L^2(p)$ write $d_j(n)=e^{ik_j\cdot Y}$ and
$$
|\Psi\rangle=\frac{|0\rangle|d_0\rangle+|1\rangle|d_1\rangle}{\sqrt2},
\qquad
\chi(q)=\int e^{iq\cdot Y}p(dn).
$$
The local complex amplitude is given unit norm in this measure. Equivalently use area measure with the square root of the intensity density in each branch. With the usual quadratic probability rule, the following four readings coincide up to the indicated transformations.

**Angular integration.** Recombine the two paths with relative phase $\theta$. At one output port the intensity at $n$ is $|d_0+e^{i\theta}d_1|^2/4$. Integration gives $(1+\operatorname{Re}(e^{i\theta}\chi))/2$. The fringe contrast, maximum minus minimum divided by their sum, is $\mathcal V=|\chi|$. The phase of the fringe also supplies $\arg\chi$ when the contrast is nonzero. Independently the distribution of $Y$ gives exactly this same characteristic function. This statement does not require angular uniformity.

**Operator calculation.** Tracing direction yields a two-by-two matrix with diagonal entries $1/2$ and off-diagonal entries $\bar\chi/2,\chi/2$. Its eigenvalues and purity are
$$
\lambda_\pm=(1\pm|\chi|)/2,\qquad
\operatorname{Tr}\rho^2=(1+|\chi|^2)/2.
$$
The coefficient map of the pure joint state has this reduced matrix as its Gram matrix up to transposition. Diagonalization gives orthogonal direction partners for the nonzero eigenvalues after normalization. Thus the eigenvalues are precisely the squared Schmidt coefficients of [Q, 34294–34308]. Entanglement entropy in nats is $-\sum\lambda_\pm\log\lambda_\pm$, with $0\log0=0$. The state is a product exactly when $e^{iq\cdot Y}$ is constant almost everywhere, by the equality condition in the triangle inequality.

**Connection to the previous norm calculation.** For the unit field $e^{iq\cdot Y}$ on the cut the squared residual after projection onto constants is $1-|\chi|^2$. The same number equals $2(1-\operatorname{Tr}\rho^2)$. Angular variance and reduced linear entropy have become exactly related for this preparation. The formula holds for each $q$, without a Gaussian approximation.

# From a common source to a Bell experiment

The nonlocal volume clause places separated observations in one physical description. QM T17 describes correlations carried from the common emission, and T18 characterizes nonfactorization [Q, 30938–30962, 34294–34308]. The preceding preparation gives a direct calculation of how much nonfactorization the phase generates.

## Optimization in the two channels

In Schmidt bases the state is $\sqrt{\lambda_+}|00\rangle+\sqrt{\lambda_-}|11\rangle$. Let $s=2\sqrt{\lambda_+\lambda_-}=\sqrt{1-|\chi|^2}$. Use the ordinary Pauli operators $X,Y,Z$ on each two-dimensional support, allowing a harmless extension when the rank drops. $X$ swaps the basis vectors, $Y$ swaps with factors $i,-i$, and $Z$ gives opposite signs. Applying these operations shows that the spin correlation matrix is $C=\mathrm{diag}(s,-s,1)$. The mixed entries vanish by orthogonality or cancellation of imaginary contributions. Hence the correlation of unit settings $a,b$ is $a^TCb$.

**Geometric optimization.** For fixed $b,b'$ optimize the two first-side settings along $C(b+b')$ and $C(b-b')$. The two arguments before applying $C$ are orthogonal and can be written $2\cos\alpha\,u,2\sin\alpha\,v$ with $u,v$ orthonormal. The maximum over $\alpha$ is $2\sqrt{|Cu|^2+|Cv|^2}$. Since $u_z^2+v_z^2\le1$, its square is at most $4(1+s^2)$. The $zx$ plane attains it. This is the pure-state instance of the two-qubit criterion [H].

**Algebraic realization.** Choose $A=Z,A'=X$, $B=(Z+sX)/\sqrt{1+s^2}$ and $B'=(Z-sX)/\sqrt{1+s^2}$. Anticommutation gives dichotomic observables. The CHSH combination $A\otimes(B+B')+A'\otimes(B-B')$ has expectation $2(1+s^2)/\sqrt{1+s^2}$. Together the two calculations give
$$
\mathcal B_{\max}=2\sqrt{2-|\chi|^2}.
$$
For binary qubit effects the extremal observables have eigenvalues in $\{-1,1\}$ by spectral decomposition and linearity in each setting. Constant settings commute with the other setting on their side and give at most two, as seen by diagonalizing that side. The optimization therefore covers general binary measurements on the support. The two calculations give an upper bound and saturation, not two independent postulate-free proofs.

**Locality check.** For local predetermined signs the CHSH sum is $\pm2$ pointwise since one of $b+b',b-b'$ vanishes. Local stochastic responses obey the same bound by convexity given setting-independent source data and conditional factorization. In the quantum model summing the second party's outcomes replaces its effects by $I$, leaving the first marginal independent of its choice. Bell violation and controllable superluminal transmission are therefore distinct. The path and angular factors need independent spacelike laboratories before this becomes a spacetime Bell experiment. Joint access within one apparatus only tests the tensor-factor calculation.

# What a lost fringe can and cannot establish

For the round front with pure coherent preparation write $z=R|q|=R|\Delta p_{\mathrm{mech}}|/\hbar$. Moving the radius through a half phase period changes the direction record even when the source intensity stays perfectly isotropic. The following benchmarks are dimensionless. $S_A$ is the reduced von Neumann entropy in nats.

| $z$ | Signed overlap | $\mathcal V$ | $S_A$ | $\mathcal B_{\max}$ |
|---|---|---|---|---|
| $0$ | $1$ | 1.000 | 0.000 | 2.000 |
| $\pi/2$ | $2/\pi$ | 0.637 | 0.474 | 2.526 |
| $\pi$ | $0$ | 0.000 | 0.693 | 2.828 |
| $3\pi/2$ | $-2/(3\pi)$ | 0.212 | 0.670 | 2.796 |
| $2\pi$ | $0$ | 0.000 | 0.693 | 2.828 |

The first zero is followed by a phase reversal and a partial revival. In this family increasing the radius can lower the reduced entropy. The future orientation of the sphere is maintained throughout. A claim of irreversible entropy production must specify which physical record has become inaccessible and whether subsequent coupling can recover it.

## A control with identical visibility

Let the direction take finitely many values $n_j$ with probabilities $p_j$. This also describes a finite angular apparatus. Write $|\phi_j\rangle=(|0\rangle+e^{iq\cdot Rn_j}|1\rangle)/\sqrt2$. Compare
$$
|\Phi\rangle=\sum_j\sqrt{p_j}|\phi_j\rangle|j\rangle,\qquad
\rho_{\mathrm{mix}}=\sum_j p_j|\phi_j\rangle\langle\phi_j|\otimes |j\rangle\langle j|.
$$
Any common phase in each branch is absorbed into $|j\rangle$. Discarding the direction gives the same path matrix in both preparations. All angular counts and all path fringes agree. The mixture is a convex sum of product states and its local statistics admit the classical shared index $j$. The pure state violates the bound whenever $|\sum_j p_j e^{iq\cdot Rn_j}|<1$ with suitable measurements. Diagonal-only measurements of direction cannot detect this distinction, as their matrix elements between different $j$ vanish.

**A minimal realization.** Use two opposite directions with equal weight and $q\cdot Rn_1=\pi/2$. The two conditional path states are orthogonal because their relative phases differ by $\pi$. A balanced coherent recombination of the two direction ports can access the missing off-diagonal terms. Randomizing their relative phase implements the control. This test fixes the amplitude coupling that matters for T17 and T18. Both preparations share the same source geometry and single-mode intensity.

**Outcome scope.** [T, 7051] assigns registration to the apparatus. Conditioning on one recorded sector and tracing over all sectors have different mathematical meanings [Q, 35519–35539]. The joint amplitudes supply a law for these records given the quadratic rule. They do not select a unique global branch by unitary evolution. Individual indeterminism is explicit in [Q, 48653–48678].

**A tunable control for the figure.** In the Schmidt bases of Section 5 retain the diagonal entries of the joint state and multiply the two cross terms between $|00\rangle$ and $|11\rangle$ by $d\in[0,1]$. A random phase flip on the direction Schmidt partner with probability $(1-d)/2$ does exactly this. The path marginal and its fringe are unchanged. The correlation matrix becomes $\mathrm{diag}(ds,-ds,1)$, so the same optimization gives $\mathcal B_{\max}=2\sqrt{1+d^2(1-\mathcal V^2)}$. The limit $d=0$ is a separable mixture in the Schmidt basis. This is a different dephasing basis from the direction-bin control above. Only for the pure joint state may the reduced entropy here be read directly as entanglement entropy.

# Time's arrow and the cost of forgetting direction

[T, Theorem 9, 1318–1454] treats an isotropic random walk and the Gaussian entropy law. The elementary sphere provides an exact result before the Gaussian limit. Let $X$ have a positive spatial density $f$, take a fresh independent direction $N$ with law $\mu$, and form $Z=X+RN$. Use differential entropy $h(X)=-\int f\log(f\ell^3)dx$ with fixed reference length $\ell$. Assume all entropies below finite. The physical entropy in this positional description is $k_B h$.

## A finite-step balance in two forms

**Geometry of the record.** For each $n$, the map from $X$ to $Z$ is a volume-preserving translation. Therefore $h(Z|N)=h(X|N)$ and
$$
h(Z)-h(X)=I(Z;N)-I(X;N).
$$
Here mutual information is the relative entropy of the joint law against its product marginals. The subtraction follows by expanding the logarithms and holds even for correlated input. With a fresh direction the second term vanishes. The increase is exactly the information now shared between position and direction. Retaining the direction makes the motion invertible.

**Density algebra.** For independent input write $f_n(x)=f(x-Rn)$ and $g=\int f_n\,d\mu$. Integrating out the logarithm of $g$ gives
$$
h(g)-h(f)=\int d\mu(n)\int f_n(x)\log\!\frac{f_n(x)}{g(x)}\,dx\ge0 .
$$
The inequality follows from $r\log r-r+1\ge0$. Equality would imply $f_n=g$ almost everywhere for almost all directions. Choosing two distinct such directions makes $f$ invariant under a nonzero translation. Equal masses in all translates of a fundamental slab contradict unit mass on $\mathbb R^3$. Thus the increase is strict for $R>0$. Uniform equilibrium on a periodic domain is an exception to the noncompact conclusion. No Gaussian or thermodynamic limit entered.

**A reversal test.** Let $Y$ be a smooth independent Gaussian and $X=Y-RN$. The marginal of $N$ is still uniform, but the next step gives $Z=Y$. By the strict independent calculation applied to $Y$ and $-N$, $h(X)>h(Z)$. Thus a prepared correlation can undo the increase without changing $+ic$. Reversing a distribution of displacements differs from reversing the complete position-direction state. This identifies exactly which version of a Loschmidt objection the random-flight calculation answers.

**What this buys.** The same retained translations conserve the quadratic amplitude norm in Section 2 and preserve joint positional information here. Removing directional resolution produces two different losses. One is a squared Hilbert-space residual. The other is mutual information in nats. Section 4 gives an exact conversion for reduced linear entropy in a particular pure preparation. There is no universal identification of these three quantities.

# The same angular law at successive scales

Let $Y_1,\ldots,Y_m$ be independent copies of the radius-$R$ displacement. Coherently imprint the relative phase $q\cdot Y_i$ on each of $m$ fresh direction registers. The two collective direction states are tensor products, so their overlap equals
$$
\chi_m(q)=\mathbb E e^{iq\cdot\sum_i Y_i}
=\chi_R(q)^m .
$$
This is a direct matching of flight statistics and interferometry. The Bell calculation uses joint coherent access to the entire direction register. If every interaction instead keeps the same $n$, the displacement is $mRn$ and the overlap is $\chi_{mR}(q)$. At $m=2$ and $R|q|=\pi/2$ the fresh model predicts $4/\pi^2$ and the persistent model predicts zero. Both single-step laws are isotropic.

## Wave, diffusion and the clock constraint

**Geometry.** Rotational invariance gives $\mathbb E n_i n_j=\delta_{ij}/3$ by taking the trace. For a fixed direction $a$ of unit length, $\mathbb E(a\cdot n)^4=1/5$ by uniformity on $[-1,1]$. Taylor expansion with opposite rays paired therefore gives for smooth bounded data with bounded derivatives through order six
$$
M_R f=f+\frac{R^2}{6}\Delta f+\frac{R^4}{120}\Delta^2 f+O(R^6).
$$
The fourth derivative contraction follows by polarization of the fourth moment. The wave equation of Section 3 uses the same second moment but retains a radial derivative. For repeated resetting, $R^2=6D\Delta t$ gives infinitesimal generator $D\Delta$.

**Phase.** Set $\Delta t=t/m$. The logarithm of the sinc near zero is $-z^2/6-z^4/180+O(z^6)$, by the Taylor series. At fixed wave vector this gives
$$
\log\chi_m(q)=-Dt|q|^2-\frac{D^2t^2|q|^4}{5m}+O(m^{-2}).
$$
The limit is the heat multiplier. Since the absolute multipliers are at most one, Plancherel and dominated convergence give strong convergence on $L^2$. The correction has the same sign and coefficient for the matched phase experiment. It follows without fitting a fourth moment.

**An essential distinction of scales.** Real fronts obey $R=c\delta$ for a flight duration $\delta$. At fixed $c$ and fixed elapsed time, subdividing with $\delta=t/m$ gives mean-square displacement $c^2t^2/m$, which vanishes. Physical diffusion uses a fixed microscopic reset time and coarse observation, or rescales space by $1/\sqrt m$ in a long-time limit. For fixed $\delta$, matching $6Dt=mR^2$ at $t=m\delta$ gives $D=c^2\delta/6$. The sphere alone supplies no universal reset interval.

For the three-dimensional heat kernel with coordinate variance $2Dt$, direct Gaussian integration gives $h=\frac32\log(4\pi eDt/\ell^2)$. Thus $dS/dt=3k_B/(2t)$ in that regime. A single shell is singular in three-dimensional volume. Weak convergence by itself does not prove an entropy convergence theorem.

# Curvature read from the same angular experiment

Can the characteristic function retain information about gravity? Work in a smooth Lorentzian spacetime with a torsion-free metric connection. At the apex choose an orthonormal frame $e_0,e_i$ and null directions $k=e_0+n^ie_i$ normalized by $-k\cdot e_0=1$. Use affine distance $r$ in length units, below conjugate points. $r$ agrees with $c\Delta t$ to leading order in the local frame. Use the sign convention in which the optical tidal matrix $\mathcal R$ has trace $R_{ab}k^ak^b$ and the screen equation is $\mathcal D''=-\mathcal R\mathcal D$.

## Geometry of an apex cut

Vary the initial direction along two orthogonal unit angular tangents. Differentiating the geodesic equation in the variation parameter and commuting the covariant derivatives gives the Jacobi equation above in a parallel screen basis. At a point source the two separation vectors vanish and their derivatives form the identity. Consequently $\mathcal D(0)=0$, $\mathcal D'(0)=I$, $\mathcal D''(0)=0$ and $\mathcal D'''(0)=-\mathcal R(0)$. The screen determinant gives
$$
\frac{dA_r}{r^2d\Omega}=1-\frac{r^2}{6}F(n)+O(r^3),\qquad
F(n)=R_{00}+2R_{0i}n_i+R_{ij}n_i n_j .
$$
The remainders are uniform on the compact angular sphere in a smooth normal neighbourhood. Here $R_{ab}$ denotes frame components of Ricci at the apex. The determinant is insensitive to trace-free screen distortion at this order. Shear information requires more than the area.

**Which distribution is sampled?** Select uniformly in physical area on this cut and map the selected point back to its initial direction. Normalizing both numerator and denominator gives
$$
dp_r(n)=\left[1-\frac{r^2}{6}(F(n)-\langle F\rangle_\mu)+O(r^3)\right]d\mu(n).
$$
A detector counting all rays from a uniformly emitting source generally samples a different measure. If ray number is conserved, increased ray density exactly compensates smaller collecting area in a fixed angular pencil. That observer still samples $d\mu$. Physical-area selection is an explicit protocol. Multiplying counts by an uncalibrated response could mimic the curvature signal.

## Recovery in angular modes

Write $Q_{ij}=R_{ij}-\delta_{ij}\sum_l R_{ll}/3$. The centered $F$ is $2R_{0i}n_i+Q_{ij}n_in_j$. The fourth moment is the sum of the three pairwise Kronecker products divided by 15, by polarization of $\langle(a\cdot n)^4\rangle=|a|^4/5$. Odd moments vanish. Thus
$$
\mathbb E_r n_i=-\frac{r^2}{9}R_{0i}+O(r^3),\qquad
\operatorname{Cov}_r(n_i,n_j)=\frac{\delta_{ij}}3-\frac{r^2}{45}Q_{ij}+O(r^3).
$$
The mean product only affects order four. Normalizing removed the monopole. An absolute area measurement restores $\langle F\rangle_\mu=R_{00}+\sum_i R_{ii}/3$.

# A cross-check between optics, gravity and transport

The previous section computes what the cut does to an angular measure. It now becomes possible to eliminate that measure between three experiments. On the same calibrated cut use a tangent-space displacement $Y=rn$ and program the phase $q\cdot rn$ against the initial direction. These are observables on the source's angular chart. A phase accumulated along an arbitrary curved trajectory would require its actual path integral.

## The curvature coefficient from a loss of contrast

Let $a$ be a unit test axis and $u$ an inverse length. Define the measured length-squared coefficient
$$
L_a(r)=\lim_{u\to0}\frac{1-\mathcal V(ua)^2}{u^2}.
$$
For independent copies $n,m$, squared visibility is the average of $\cos(ur\,a\cdot(n-m))$. The bounded angular support permits termwise differentiation. Hence $L_a=r^2\operatorname{Var}_r(a\cdot n)$. Alternatively the negative Hessian of $\log\chi$ at zero gives the covariance by differentiating its Fourier integral. Combining with the pure-state CHSH calculation yields
$$
\begin{aligned}
L_a(r)&=\operatorname{Var}_r(a\cdot Y)
=\lim_{u\to0}\frac{\mathcal B_{\max}(ua)^2-4}{4u^2}\\
&=\frac{r^2}{3}-\frac{r^4}{45}a^i Q_{ij}a^j+O(r^5).
\end{aligned}
$$
Thus $45(L_b-L_a)/r^4$ tends to $Q_{aa}-Q_{bb}$ for two unit axes, where $Q_{aa}=a^iQ_{ij}a^j$. In a repeated local flight with independent selections, the covariance contribution to the diffusion tensor is $L_a/(2\delta)$ per coordinate for a step time $\delta$. A reset of the same local law is required. Following a long walk through unrelated curved cuts would change the coefficients.

**What is eliminated.** The full displacement law, complex fringe and accessible entanglement are no longer three independent functions in this model. Knowledge of the displacement law predicts the ideal complex fringe. For a pure balanced preparation it predicts the entropy and optimized Bell value. Conversely complex fringes at all $q$ determine the displacement law by Fourier uniqueness. Visibility alone loses the odd part at leading order. An independent angularly resolved area measurement predicts the quadrupole coefficient under the specified weighting. This is a cross-check of common coupling, not an additional field equation.

**What could falsify the match.** First measure the angular law and the phase profile without fitting the fringe. Compare the predicted and observed complex fringe. Then independently test purity and coherent access to the direction modes before comparing the Bell maximum. A smaller value at a nonoptimal setting is not a violation of the formula for a maximum. A failure of the area-weighted prediction with the other relations intact points first to the area calibration, source weighting or optical model. The flat version of the match can also be realized by ordinary controlled translations. Agreement alone cannot identify a unique ontology of time.

# How much of gravity follows?

A light cone fixes a conformal metric. A calibrated family of neighbouring light cones, given metric propagation and affine normalization, provides optical curvature information. A rule relating that curvature to matter is a further physical question. The distinction becomes exact in two short calculations.

## Reconstruction from the sky

Let $D_{ab}$ be any symmetric tensor whose null contractions vanish. Section 1 applied to the possibly degenerate difference gives $D=f g$. Thus knowing the absolute focusing function $F(n)$ in every direction determines Ricci modulo one metric multiple. One can count the information directly. A constant, three dipole coefficients and five trace-free quadrupole coefficients give nine independent real numbers out of ten. A term proportional to $g$ is invisible to every null contraction. The area quadrupole alone cannot recover the full Riemann tensor or distinguish every vacuum spacetime.

## How a heat law changes the conclusion

[G, 10265–10288] uses an equilibrium horizon pencil, as in the thermodynamic field equation argument [J]. Its initial data differ from an apex. Now $\mathcal D(0)=I$, $\mathcal D'(0)=0$, so $\mathcal D=I-\lambda^2\mathcal R(0)/2+O(\lambda^3)$. The fractional area deficit is $\lambda^2 R_{kk}/2$ to leading order. Using the apex coefficient $1/6$ would change the inferred coupling threefold.

Take units $c=1$. Choose orientations so the heat and area deficit have the same sign. Suppose their leading terms on a short pencil of area $A$ and length $\epsilon$ are $\delta Q=\kappa A\epsilon^2 T_{kk}/2+o(\epsilon^2)$ and $\delta S=\eta A\epsilon^2 R_{kk}/2+o(\epsilon^2)$. The heat coefficient is the integral of the boost weight $\kappa\lambda$. The entropy coefficient assumes a constant entropy per area $\eta$. At $T_U=\hbar\kappa/(2\pi k_B)$, the equality $\delta Q=T_U\delta S$ for every direction gives
$$
R_{kk}=\gamma T_{kk},\qquad \gamma=\frac{2\pi k_B}{\hbar\eta}.
$$
By the null reconstruction above, $R_{ab}-\gamma T_{ab}=f g_{ab}$. Conservation $\nabla^a T_{ab}=0$ and the contracted Bianchi identity give $df=dR/2$. Integration on a connected region yields $G_{ab}+\Lambda g_{ab}=\gamma T_{ab}$. The calibration of $\eta$ and the integration constant have not been smuggled into the cone.

**The second route and its price.** If the metric variation of a common gravitational action has density $(G^{ab}+\Lambda g^{ab})/(2\gamma)$ and the total material variation has density $-T^{ab}/2$ against $\delta g_{ab}$ with invariant volume, stationarity gives the same equation by arbitrary compactly supported variations. This algebraic completion uses the chosen action class. A Lovelock classification [L] constrains an explicitly restricted class of natural metric tensors. Rotation of a sphere by itself supplies neither that class nor the heat law. The two endings share the calibrated metric and interpretation of total stress.

# How much of quantum dynamics follows?

The wavelength sets a scale of action even when we have not yet specified a probability law. The distinction can be tested by asking which steps remain unchanged if one changes that law.

## Translation, momentum and the slow clock

In a flat homogeneous region use translations $T_a f(x)=f(x-a)$ of a scalar complex profile and phase multipliers $B_b f(x)=e^{ib\cdot x/\hbar}f(x)$. The latter encode a momentum increment $b$ by the wavelength calibration. Applying both operations to a test function gives
$$
T_a B_b=e^{-ia\cdot b/\hbar} B_b T_a .
$$
Differentiation on Schwartz functions gives $P_j=-i\hbar\partial_j$, $X_i=x_i$ and $[X_i,P_j]=i\hbar\delta_{ij}I$. This is a concrete representation. Allowing scalar profiles, arbitrary phase gradients and their coherent linear superposition is substantive. This calculation does not prove uniqueness of all representations, particle statistics or multiparticle dynamics.

For a rest clock with phase $-mc^2\tau/\hbar$, proper time on a uniform trajectory gives the Lagrangian $L=-mc^2\sqrt{1-v^2/c^2}$ if the accumulated phase equals the action divided by $\hbar$. Differentiating gives $p=\gamma_v mv$, and $p\cdot v-L=\gamma_v mc^2$. Equivalently the calibrated covector has norm $-m^2c^2$. Both readings give
$$
E(p)=\sqrt{m^2c^4+c^2|p|^2},\qquad
0\le\frac{|p|^2}{2m}-(E-mc^2)\le\frac{|p|^4}{8m^3c^2}.
$$
The bounds follow from the tangent and second-order remainder for $\sqrt{1+x}$ on $x\ge0$. After removal of the rest phase, linear propagation by this positive branch gives the free Schrödinger multiplier to leading order. For $|p|\le P$ the norm error on unit states is bounded by $|t|P^4/(8\hbar m^3c^2)$ using the chord bound. The sphere plus the massive clock thus explains the free dispersion within this realization. It does not select a general interaction potential.

## What fixes the probability exponent?

For a scalar local amplitude assume phase-insensitive nonnegative response $w(z)=g(|z|^2)$ with $g(1)=1$. Suppose a lossless splitter preserves the total response, and can send intensity $x+y$ into distinguishable outputs $x,y\ge0$ in any proportion for $x+y\le1$. Additivity over those outputs gives $g(x+y)=g(x)+g(y)$. Nonnegativity implies monotonicity, subdivision gives $g(k/m)=k/m$, and rational bounds give $g(x)=x$. This is the quadratic law with its calibration premise exposed. Spatial isotropy fixes the reference area. It allows every normalized law proportional to $|\psi|^p d\mu$ for $p>0$ on bounded nonzero profiles. The splitter test excludes the other powers. A 50–50 split of unit amplitude has total response $2^{1-p/2}$ before any renormalization.

# What to simplify in the original chains

## Quantum mechanics

At T7, T10 and T11 [Q, 17281, 22827, 24066], separate the clock dispersion, translation phase and detector response tests of Section 12. Each uses $h$ differently. At T17 and T18 [Q, 30938–30962 and 34294–34308], insert the controlled pair of Section 4 before the general Schmidt statement. It supplies a family of joint wavefronts with computable Schmidt rank and a specific preparation where correlations exceed the Bell bound. Include the dephased control from Section 6. That comparison keeps the common apex, the null surface and all intensities fixed while changing only the coherence made available to measurement.

## General relativity

At [G, 10267–10281] place the two Jacobi initial conditions side by side. A newly formed sphere and a pre-existing equilibrium pencil yield different coefficients. The former permits a direct curvature reconstruction. The latter is appropriate to the horizon heat argument. Distinguish absolute area, normalized area and conserved ray count. Retain the common coupling to total stress where the horizon or variational argument warrants it. A universal leading coefficient is compatible with field-dependent lower-order curvature terms.

## Thermodynamics

At T9 [T, 1318–1454] put the finite-step information balance before the Gaussian asymptotic rate. It works immediately for initial densities of finite entropy under the stated integrability assumptions. Include the prepared reverse correlation. At [T, 7051] retain the distinction between the measure and the apparatus. A register can be inaccessible in one experiment and coherently recombined in another. The disappearance of fringes and the thermodynamic irreversibility of a detector need different evidence.

## Answer to the organizing question

**What is implicit?** With the stated local geometry, the sphere fixes all angular moments, the full normalized boundary multiplier, the two-front composition law, the relative directions of null propagation and the wavelength-to-phase calibration. The decision to keep, coherently couple or forget the directional record then yields quantitatively related structures. The same characteristic function predicts a flight statistic, a fringe, the pure-state Schmidt spectrum and an optimized Bell value. The same second angular moment controls transport and the leading small-phase contrast loss. The curvature correction identifies which part of gravity can enter that comparison.

**What remains physically independent in this derivation?** The general principles of material response, coherent state preparation and composition, probability readout, renewal of the angular record, and the field equation or horizon constitutive law are used where declared. These are dependencies of the present proofs, not a claim that each is logically independent of every possible formulation of the full programme. No percentage of all physics is defined by this exercise.

The strongest economy is experimentally meaningful. A measured angular law can replace several independently fitted response functions. A single failed comparison can locate the broken identification. The gain is smaller if each experiment is allowed to choose a different hidden angular weight or a different phase profile after seeing the result.

# Reciprocal generation and reconstruction

At an event the source and the subsequent front play different roles. At the next event a point on that front can become a source. QM Theorem 21.17 [Q, 32722–32742] gives this physical content to Huygens generation. The following construction makes explicit what can be recovered from a family of descendants. It uses one flat calibrated patch and simultaneous cuts in its source frame.

## Geometric channel

Let $S_R(a)=\{a+Rn:|n|=1\}$. With $R,S>0$ the union of the daughter surfaces is
$$
\bigcup_{y\in S_R(a)} S_S(y)
=\{x:|R-S|\le |x-a|\le R+S\}.
$$
The triangle and reverse triangle inequalities give necessity. For a target distance $r$ in the interval choose two directions of relative cosine $(r^2-R^2-S^2)/(2RS)$ and rotate their resultant to the target direction. The zero resultant when $r=0$ needs no rotation. Thus the advancing **outer** envelope is the original sphere at radius $R+S$. The inner boundary, when nondegenerate, is also an envelope. A choice of the future outer envelope is essential.

For a smooth convex surface, knowledge of all its supporting plane offsets $h(u)=\sup_x u\cdot x$ for unit $u$ recovers the enclosed convex body by intersecting $u\cdot x\le h(u)$. For a sphere this follows directly by choosing $u$ along $x-a$ for every excluded point. The outer offsets here are $a\cdot u+R+S$. Subtracting $S$ recovers the parent offsets. More explicitly the antisymmetric part in $u$ is $a\cdot u$ and the symmetric part is $R+S$. This reconstructs the centre and parent radius from the complete outer cut and elapsed time. One isolated daughter centre admits a sphere of possible parents if no radial normal is given.

## Algebraic channel

The radial label can be propagated by the phases $e^{iRk\cdot n}$. Multiplying by $e^{iSk\cdot n}$ gives the advanced phase at fixed $n$. Dividing by this same unit phase recovers the original field at every spatial frequency. This inverse uses the retained label. A second independent angular integral gives the shell law of §3 instead. Inverting a direction average by division by $\mathrm{sinc}(R|k|)$ has no bounded inverse on $L^2$. Unit vectors supported on bands approaching a zero sphere have image norm tending to zero. The zero spheres themselves have Lebesgue measure zero, so this particular map is still injective on $L^2$. Instability, information lost by a projection on the larger space, and failure of set reconstruction are distinct issues.

The ability to move the apex has an additional affine consequence. For $D_{a,s}(x)=a+s(x-a)$ and $s>0$,
$$
D_{a,s}D_{b,1/s}(x)=x+(1-s)(a-b).
$$
Direct expansion proves it. At any fixed $s\ne1$ arbitrary centres generate every translation. This is a statement about available transformations. It guarantees a physical symmetry only when the compared preparations and laws transform with the construction.

# Why an apex displacement generates the phase

Section 4 permitted a controlled phase. We now obtain it physically from two emissions with the same spectrum and shape. Prepare an equal coherent superposition of two labelled source positions $a_0,a_1$ separated by $d=a_1-a_0$. A retained orthogonal path label is needed for the bipartite experiment. Take scalar outgoing propagation with the same local polarization convention, no intervening scatterers and a resolved frequency $\omega=ck$. Here $k$ is a positive wave number. Independent emissions with random relative phase would not meet the preparation.

## Geometric channel through a path difference

In three spatial dimensions the radial wave result of §3 gives an outgoing harmonic factor $e^{ik|x-a|}/|x-a|$ away from the source. Indeed multiplication by the radius reduces the radial wave equation to the one-dimensional wave equation. On a distant cut $x=Ln$, with $|a|\le A<L$, put $\ell_a=|Ln-a|$. Rationalizing gives
$$
0\le\ell_a-L+n\cdot a
=\frac{|a|^2-(n\cdot a)^2}{\ell_a+L-n\cdot a}
\le\frac{A^2}{2(L-A)} .
$$
Also $|L/\ell_a-1|\le A/(L-A)$. After removing the common factor $e^{ikL}/L$ the error relative to $e^{-ikn\cdot a}$ is bounded uniformly by $A/(L-A)+kA^2/[2(L-A)]$, using the chord bound. This proves convergence of the normalized angular vectors in $L^2$ for fixed $A,k$. The normalized overlap is therefore
$$
\chi_d(k)=\int e^{-ikn\cdot d}p(dn)
=\frac{\sin(k|d|)}{k|d|}
$$
for a uniform source in the last equality. With $k=2\pi/\lambda$, the first zero occurs at $|d|=\lambda/2$. The action relation $p_{\mathrm{ray}}=\hbar k$ converts this path separation into a recoil-phase measurement. For a finite-band source with orthogonal frequency channels and spectral probability $w(dk)$, tracing frequency gives $\int\chi_d(k)w(dk)$ instead. The first zero can shift or disappear.

## Algebraic channel through translation

For a translated source profile $f_a(x)=f(x-a)$, substitution in the Fourier integral gives $\widehat f_a(\xi)=e^{-i\xi\cdot a}\widehat f(\xi)$. On the outgoing shell $\xi=kn$ this is exactly the phase above. A common translation-invariant propagation multiplier cancels from the relative phase, with its squared modulus included in the normalized angular weight. Profiles here may be taken smooth and localized with nonzero emission on the selected shell. An ideal monochromatic shell is interpreted as an angular mode space or a resolved spectral limit, not a normalizable three-dimensional plane wave.

**Reduction in input.** In this geometry $R q=-kd$ matches the dimensionless phase in §4. One no longer needs an adjustable phase mask or a separate fringe shape. The flight radius $R$, source separation $|d|$ and screen distance $L$ have distinct roles. Coherence, equality of the source profiles, translation covariance and the retained label have not been derived from apex mobility.

# Detector response from spherical transport

[Q, T11, 24204 and 24328–24337] considers phase invariance and flux. Theorem 15.1F [Q, 24980–25093] specifies comparison over an accessible dilation range. This qualification permits a particularly short proof. Work with a scalar outgoing pulse of the same frequency and duration at the two detectors. Write $z$ for amplitude modulus per local area convention and $w(z)$ for counts per area over the pulse. Assume the same phase-insensitive response at both radii. Compare otherwise identical trials, removing the inner detector for the outer trial.

## Geometric channel through the same pencil of rays

Along an unattenuated outgoing scalar spherical pulse the modulus changes from $z$ to $z/s$ when $R$ changes to $sR$. This is the radial $1/R$ amplitude of §15. The area of a fixed solid angle changes by $s^2$. Equality of expected counts in that pencil gives
$$
s^2w(z/s)=w(z),\qquad
\frac{w(z/s)}{(z/s)^2}=\frac{w(z)}{z^2}.
$$
Along every finite chain of available comparisons the quotient is constant. Whenever all positive moduli of interest are connected, $w(z)=Cz^2$ throughout. Zero dark counts fix $w(0)=0$. Normalizing the complete record then gives the Born weights. This argument concerns comparable local detector responses. A probability density renormalized independently at every radius without any comparison of absolute counts need not pass this test.

One fixed ratio $s>1$ alone admits $w(z)=z^2[1+\epsilon\cos(2\pi\log(z/z_0)/\log s)]$ for $0<\epsilon<1$, $z_0>0$. For two ratios with irrational ratio of logarithms, valid for all $z>0$, continuity restores uniqueness. The logarithmic quotient has the two logarithms as periods. Among $N+1$ integer multiples of one period reduced modulo the other, two lie in the same one of $N$ equal bins. Their difference gives a nonzero period tending to zero along a sequence. Integer multiples approximate any prescribed shift. Continuity makes every shift a period. A finite accessible interval requires the comparison-chain argument above.

## Algebraic channel through mode mixing

Take independently countable alternatives and a response additive over disjoint recorded modes. A norm-preserving two-mode mixer can carry $(z,0)$ to $(z\cos\theta,z\sin\theta)$ by a real rotation. Conservation of total counts for every such choice yields the nonnegative additive function of intensity proved linear in §12, after fixing one count scale. Applying global phase freedom removes the phase of $z$. For a vector of higher multiplicity the same rotations split a component repeatedly. For a measurable aperture with a fixed count measure, extend from simple fields by $L^2$ approximation. In fact the $L^1$ difference of squared moduli is bounded by $(\|\psi\|_2+\|\phi\|_2)\|\psi-\phi\|_2$ by Cauchy–Schwarz. This defines the continuous extension uniquely.

The physical alternatives are an unattenuated radial count comparison and a calibrated family of lossless mode mixers. They select the same exponent by different tests. Neither proof substitutes phase symmetry for the physical response test.

# The singlet, the dipole and the common source

QM T13, T17 and T18 [Q, 27621–27705, 30938–31010, 34294–34308] connect rotational symmetry, joint preparation and nonlocality. Two systems born at a common event have access to the same outgoing directions. What selects the correlation $-a\cdot b$? A condition on the readout sector is necessary. The calculation here concerns spin settings and complements the path and direction experiment of §4.

## Geometric channel through the first spherical harmonic

For an axis $a$ put $u_a(n)=\sqrt3\,a\cdot n$. Its norm for a unit axis is one because $\int n_i n_j\,d\mu=\delta_{ij}/3$. Oppositely oriented dipole profiles have normalized overlap
$$
\int u_a(n)[-u_b(n)]\,d\mu(n)=-a\cdot b .
$$
More precisely, suppose the binary correlation is linear in each measurement axis extended to $\mathbb R^3$, invariant under joint rotations and perfectly anticorrelated on identical unit axes. It is $a^TDb$. Invariance under half-turns about the coordinate axes makes $D$ diagonal. Quarter-turns equate its diagonal entries. Equal-axis anticorrelation fixes their common value to $-1$. Thus the dipole overlap is the unique correlation in that class. The scalar product is symmetric under interchange. The minus sign comes from opposite response.

With unbiased signs $\alpha,\beta=\pm1$, solving the four linear equations for normalization, the two means and the correlation gives $p_{\alpha\beta}=(1-\alpha\beta\,a\cdot b)/4$. Summing either label gives $1/2$. Choosing orthogonal $a,a'$ and $b=-(a+a')/\sqrt2$, $b'=-(a-a')/\sqrt2$ gives $2\sqrt2$. The upper bound follows from $|b+b'|+|b-b'|\le2\sqrt2$ by Cauchy–Schwarz. The profiles $u_a$ exceed one in magnitude near the poles. They are overlap vectors, not local binary conditional means.

## Algebraic channel through joint rotations

Assume a pair of spin-half representations and a pure joint vector invariant under simultaneous spin rotations. The infinitesimal generator $Z\otimes I+I\otimes Z$ forces the coefficients of $|00\rangle,|11\rangle$ to vanish. The $X$ generator sends both remaining basis vectors to $|00\rangle+|11\rangle$, so their coefficients are opposite. The normalized vector is $(|01\rangle-|10\rangle)/\sqrt2$ up to phase. Direct application of $Y$ verifies invariance under the last generator. Each paired Pauli product along the same axis has eigenvalue $-1$ on this state. Mixed axes have zero expectation by a half-turn leaving one axis fixed and reversing the other. Linear spin observables give $-a\cdot b$ and the same probabilities.

**Control.** Let an isotropic source send a uniform direction $n$ and its opposite with ordinary local sign detectors. The two hemisphere signs differ on lunes of total area $4\theta$ on the unit sphere, since the projected azimuth is uniform and the axes subtend $\theta$. The resulting correlation after the opposite sign is $-1+2\theta/\pi$. It has the same rotational covariance and equal-axis anticorrelation. It differs at $\theta=\pi/3$ and obeys CHSH. This isolates the physical role of the dipole correlation rule or the quantum singlet preparation.

# Entanglement and the record of a single absorption

For any two normalized direction profiles $d_0,d_1$, put $g=\langle d_0,d_1\rangle$. Allow input probabilities $p,1-p$ with $0\le p\le1$ and relative phase $\theta$. These profiles need not be isotropic or monochromatic. This calculation tests how the balanced formula changes for an imperfect source.

## Two derivations of the spectrum

**Geometry of amplitude space.** Rephase one path to make $g$ real and nonnegative. Decompose $d_1=g d_0+\sqrt{1-g^2}\,e$ with $e$ orthogonal to $d_0$ when $g<1$. For any unit direction mode $v$, the intensity captured without observing the path is $p|\langle v,d_0\rangle|^2+(1-p)|\langle v,d_1\rangle|^2$. In the occupied plane use $v=\cos t\,d_0+\sin t\,e$ after choosing the relative phase for maximal projection. Write $g=\cos\alpha$. The intensity is $[1+p\cos 2t+(1-p)\cos(2t-2\alpha)]/2$. Its extrema in the plane are one half plus or minus half the length of the phasor $p+(1-p)e^{2i\alpha}$. Complex directions cannot exceed these extrema since for fixed coefficient magnitudes the interference term is extremal for real relative signs. The collinear case follows by continuity.

**Coefficient algebra.** The path matrix has trace one and determinant $p(1-p)(1-|g|^2)$. The quadratic formula gives the same eigenvalues
$$
\lambda_\pm=\tfrac12(1\pm\sqrt{1-4p(1-p)(1-|g|^2)}).
$$
For the corresponding orthogonal path eigenvectors, projecting the joint vector gives orthogonal direction vectors with squared norms $\lambda_\pm$. Normalizing the nonzero vectors constructs the Schmidt basis without a general decomposition theorem. The two nontrivial singular directions suffice even on a continuum.

A balanced output combiner gives visibility $\mathcal V=2\sqrt{p(1-p)}|g|$. With path bias $\mathcal P=|2p-1|$, §5 gives
$$
\boxed{\mathcal V^2+\mathcal P^2+\mathcal B_{\max}^2/4=2.}
$$
Hence a lost fringe due solely to imbalance must not be counted as entanglement. At $p=1$ the fringe is absent and $\mathcal B_{\max}=2$.

## Which event is actually recorded?

For disjoint pointer patches $B_j$, choose unit functions $D_j$ on those patches and a complete orthogonal projection family $P_j$. The amplitude $\sum_j D_j(n)P_j\psi$ has a single contributing component at each registered $n$. Integration gives $\|P_j\psi\|^2$. Algebraically the map $\psi\mapsto\sum_j P_j\psi\otimes D_j$ is isometric since $\sum P_j=I$. Tracing gives $\sum_j P_j\rho P_j$ and conditioning gives $P_j\rho P_j/\operatorname{Tr}(P_j\rho)$ for positive weight. This distinction preserves [Q, 35519–35539 and 48653–48678] and [T, 7051]. A single realized point is the apparatus event of that description. The isometry alone leaves all alternatives in the joint state.

For the interactive control in this edition set $s^2=4p(1-p)(1-|g|^2)$. The same Schmidt phase flip as in §6 multiplies the two transverse Pauli correlations by $d$ at any bias. The longitudinal correlation remains one. The optimized result is therefore $2\sqrt{1+d^2s^2}$, with path visibility unchanged by this operation on the other factor.

# When exactly is a secondary front fresh?

[T, 1050–1088] invokes autonomous per-apex advance and locality to obtain independent increments. [T, 1241–1270] explicitly restricts the Huygens averaging identity to observables of direction. These are two different tests. We can state each using the original sphere.

## Geometric channel through conditional apertures

Let $\mathcal F_{j-1}$ contain the recorded past. Suppose that after fixing that past, the probability for the next direction $N_j$ to hit any cap depends only on its opening angle. To see why this is sufficient, use the conditional probability on $S^2$ and average the cap axis exactly as in §1. The answer is the normalized solid angle for almost every history. A countable set of axes dense in the sphere and rational thresholds, followed by approximation of continuity sets, permits a common exceptional set. Equivalently assume rotational invariance of the conditional probability kernel outside one null set. Thus for each bounded Borel $f$,
$$
\mathbb E[f(N_j)\mid\mathcal F_{j-1}]=\int f\,d\mu .
$$
Multiplying by any bounded past observable and averaging proves independence. Iterating the identity on products gives the product law for all finite strings. Conversely independent uniform draws have the indicated conditional law.

## Algebraic channel through rotations of successive factors

Let the joint law on $(S^2)^m$ be invariant under rotating each factor separately. For any bounded continuous product $\prod f_j(n_j)$, average each rotation over normalized rotation measure. Its integral becomes $\prod\int f_j\,d\mu$ since each orbit is the whole sphere. This proves product structure by uniform approximation with finite linear combinations of product functions, or by iterating the same identity on rectangle indicators. Conversely the product law has the stated invariance. Rotating all factors together is a weaker test. The persistent process $N_j=N_1$ passes every common rotation test and fails independent rotations.

**Why a round apparatus can retain memory.** Given the previous direction $n$, the density $1+\alpha n\cdot m$ relative to $d\mu(m)$ is nonnegative and normalized for $|\alpha|\le1$. It is jointly rotation invariant, symmetric under interchange and preserves the uniform marginal. Its conditional mean is $(\alpha/3)n$. Hence at stationarity $\mathbb E[N_i\cdot N_{i+k}]=(\alpha/3)^k$ by conditioning successively. The mean-square displacement of $m$ steps of length $R$ is
$$
R^2\left[m+2\sum_{k=1}^{m-1}(m-k)(\alpha/3)^k\right].
$$
This is an explicit countertest to inferring independence solely from the shape and orientation of each unconditional cut. It leaves the forward speed and the one-step law unchanged. It also shows why conditioning on the recorded past matters in the entropy balance.

At constant radius increment and for $F(n)=n_z$, the angular mean vanishes on every sphere. On one persistent trajectory the time average is $N_{1z}$ almost surely nonzero. The angle-integrated identity at each radius is valid. A single-track time-average theorem needs additional sampling information.

# A finite-time conservation and dissipation calculation

The previous example distinguishes memory from irreversible loss. We now compute a process in which exact conservation, decay of spatial structure and entropy production occur together at finite times. It is a realization of the duality under fresh re-emission and a specified clock, not a derivation of every thermodynamic process from that clock.

## Geometric channel through the flight count

Take a normalized positive spatial density $f_0$ on a periodic box with smooth bounded data bounded away from zero. Each renewal changes position by a round displacement of fixed length $R>0$ modulo the box. The renewal count is Poisson with constant rate $\gamma>0$, independent of the directions. This clock is an explicit physical choice. It describes coarse completed jumps and is not used as a claim that intervals of arbitrarily short duration transport a signal by $R$.

Conditioning on count gives
$$
f_t=e^{-\gamma t}\sum_{j\ge0}\frac{(\gamma t)^j}{j!}M_R^j f_0 .
$$
Every term preserves mass and positivity. The series and its derivative converge uniformly on compact time intervals since averaging contracts the sup norm. Differentiating gives $\dot f=\gamma(M_R-I)f$. With $y=x+Rn$ modulo the box, the symmetry of $n$ and $-n$ gives
$$
\frac{dS}{dt}=\frac{k_B\gamma}{2}\int dx\,d\mu(n)
 [f_t(y)-f_t(x)][\log f_t(y)-\log f_t(x)]\ge0 .
$$
Indeed mass conservation removes the constant terms in the derivative. Exchange $x,y$ and average the two expressions. Monotonicity of the logarithm proves the sign. Equality forces translation invariance by almost every $Rn$, hence $M_R f_t=f_t$. The spectral calculation below makes that condition precise.

## Algebraic channel through the modes

For reciprocal lattice vectors $k$ the multiplier equation integrates to
$$
\hat f_t(k)=e^{-\gamma t[1-\mathrm{sinc}(R|k|)]}\hat f_0(k).
$$
The zero mode alone is fixed since $\sin x<x$ for $x>0$. Every other mode decays. Square summability and dominated convergence yield convergence in $L^2$ to the constant equilibrium. With normalized Fourier modes,
$$
-\frac{d}{dt}\|f_t\|_2^2
=2\gamma\sum_k(1-\mathrm{sinc}(R|k|))|\hat f_t(k)|^2
=\gamma\int dx\,d\mu(n)\,|f_t(y)-f_t(x)|^2 .
$$
Expanding the last square gives the equality. This rate is a quadratic contrast loss. The preceding logarithmic form gives the thermodynamic entropy rate for the chosen positional description. They share the kernel and differ in physical units.

A complete flight history determines an invertible translation of the original position. Given the history $H_t$, $h(X_t|H_t)=h(X_0)$. Therefore $S(t)-S(0)=k_B I(X_t;H_t)$. No entropy of the history itself is needed for this identity. The source of irreversibility in the reduced law is explicit. The small-wave-number coefficient is $\gamma R^2/6$. The rate must be measured or derived from the renewal physics.

# Gravity at finite phase and the first fringe zero

The small-$q$ limit in §10 samples only the first moments of the sky. An angular Fourier measurement can separate dipole and quadrupole at a finite prescribed phase. Maintain the initial-direction chart and physical-area protocol of §9. Write $b_i=R_{0i}$, $Q$ for the trace-free spatial Ricci part and $z=r|q|$ with unit axis $a$. Define $j_0(z)=\sin z/z$, $j_1=-j_0'$ and $j_2=3j_1/z-j_0$ by continuity at zero.

**Result.** For a smooth small cut, with the positive Fourier convention of §4,
$$
\chi_r(za/r)=j_0(z)-\frac{i r^2}{3}j_1(z)b\cdot a
+\frac{r^2}{6}j_2(z)Q_{aa}+O(r^3).
$$
The expansion holds at bounded dimensionless phase, including the first flat-space zero. It refers to a calibrated tangent-chart phase. The required $|q|=z/r$ must stay within a physically accessible band. The formal joint limit does not authorize frequencies beyond a wavelength cutoff.

## Geometric channel through rings

On the circle $a\cdot n=u$, the mean of $n$ is $ua$ by axial symmetry. The transverse squared length is $1-u^2$ equally divided between two axes. Thus the mean of $Q_{ij}n_i n_j$ on that ring is $(3u^2-1)Q_{aa}/2$ since $\operatorname{tr}Q=0$. Integrate these ring means with $e^{izu}du/2$. The first moment is $j_0'/i=i j_1$ and the quadrupole integral is $(-3j_0''-j_0)/2=-j_2$, by differentiating the sine quotient. Substitution in the area correction of §9 gives the formula.

## Algebraic channel through differentiation of the multiplier

Put $\xi=za$. Under the uniform integral, $n_i$ acts as $-i\partial_{\xi_i}$ and $n_i n_j$ as $-\partial_{\xi_i}\partial_{\xi_j}$. The Hessian of $j_0(|\xi|)$ is
$$
(j_0''-j_0'/z)aa^T+(j_0'/z)I .
$$
Contraction removes the trace term. The coefficient $j_0''-j_0'/z$ equals $j_2$ by the radial Helmholtz identity $j_0''+2j_0'/z+j_0=0$. This recovers both coefficients without resolving individual rings.

**An observable separation.** At $z=\pi$ the flat term vanishes and
$$
\chi_r(\pi a/r)=r^2\left(\frac{Q_{aa}}{2\pi^2}-\frac{i\,b\cdot a}{3\pi}\right)+O(r^3).
$$
Phase-sensitive observation separates the two projections. At opposite axes only the odd imaginary part changes sign. Three axial readings give $b$ and the diagonal $Q$, and three normalized sums of coordinate axes determine the off-diagonal entries by polarization. Ordinary visibility loses the signs. An unknown phase offset, a biased aperture or ray-count weighting can invalidate this inference. The result is a conditional protocol for Ricci components and does not resolve the metric multiple invisible to null contraction.

# Two routes to the gravitational equation

[G, 10013–10023] distinguishes gravitational form from Newtonian scale. [G, 10265–10309] gives a second route through boost heat and entropy. We can prove a useful algebraic uniqueness result within a narrower class without invoking the general Lovelock classification. Its restriction must be stated before the proof.

## Algebraic channel in the curvature-linear class

Assume a smooth metric in four spacetime dimensions, its Levi-Civita connection, and a symmetric local left side built by contraction from the metric and at most one Riemann tensor, with constant coefficients and no derivatives of curvature. At order zero only $g_{ab}$ is available. With one Riemann tensor $R_{abcd}$, leaving two indices free and contracting the other two in the same antisymmetric pair gives zero. Across the pairs it gives Ricci up to sign and index order. Fully contracting before adding two metric indices gives $R g_{ab}$. Additional metrics only raise, lower and contract. Thus
$$
H_{ab}=A R_{ab}+B Rg_{ab}+C g_{ab}.
$$
The differential Bianchi identity follows from the Jacobi identity for covariant derivatives in a commuting coordinate frame applied to a vector. The commutators act by curvature, and the terms where the remaining derivative acts on the vector cancel in the cyclic sum. Contracting the cyclic identity gives $\nabla^a R_{abcd}=\nabla_c R_{bd}-\nabla_d R_{bc}$ in the corresponding index convention. Contracting $b,d$ gives $2\nabla^a R_{ac}=\nabla_c R$. Consequently $\nabla^aH_{ab}=(A/2+B)\nabla_b R$. Requiring the identity for arbitrary metrics forces $B=-A/2$. For example the scalar curvature of a local conformal perturbation $g=e^{2\epsilon f}\eta$ has linear term $-6\epsilon\Box f$, obtained by substituting $\Gamma^a_{bc}=\epsilon(\delta^a_b f_c+\delta^a_c f_b-\eta_{bc}f^a)$ in Ricci. A spatial cubic $f$ gives nonzero gradient at the origin. For $A\ne0$ division leaves $G_{ab}+\Lambda g_{ab}$.

Take a common linear source $\gamma T_{ab}$. In units $c=1$, neglecting the background cosmological term in the local Newtonian comparison, $g_{00}=-(1+2\Phi)$ gives $\Gamma^i_{00}=\partial_i\Phi$ for a static weak field and $R_{00}=\Delta\Phi$ to first order. Trace reversal with slow matter gives $R_{00}=\gamma\rho/2$. Matching $\Delta\Phi=4\pi G\rho$ fixes $\gamma=8\pi G$. This step uses an empirical normalization.

## Geometric channel through null directions

The local area and heat calculation in §11 gives $\gamma=2\pi k_B/(\hbar\eta)$ independently of the curvature-linear ansatz once the horizon assumptions hold. Matching the two expressions requires $\eta=k_B/(4\hbar G)$ in these units. If the area density was set using this same $G$, the match checks normalization and supplies no independent measurement of $G$. The two calculations differ before reconstruction. Both share a metric, matter conservation and the designation of total stress as the physical source. The general Lovelock theorem [L] covers a broader mathematical question. The proof here does not assume its full conclusion.

# The Compton clock, dynamics and the meaning of conservation

The action of one cycle is $h$. At rest the clock phase is $-\omega_C\tau$ with $\omega_C=mc^2/\hbar$ [Q, 11004–11029]. What extra assumptions are needed to turn its tick into a trajectory, a unitary evolution and a conservation law?

## Geometric channel through the accumulated clock

Assume that the scalar phase of a free structureless massive probe depends locally only on its clock and is additive under concatenation. A continuous phase lift along the trajectory is available on a time interval. In the local rest frame each segment contributes $-mc^2\,d\tau/\hbar$. Partitioning and adding gives the action $S=-mc^2\int d\tau$. If coherent paths are weighted by $e^{iS/\hbar}$ with slowly varying amplitude, the usual stationary-phase condition selects the classical limit. In a finite family of path variations the suppression away from stationary points follows by writing $e^{iS/\hbar}=(\hbar/i)|\nabla S|^{-2}\nabla S\cdot\nabla e^{iS/\hbar}$ and integrating by parts on compact supports with $|\nabla S|$ bounded below. This argument does not construct an infinite-dimensional path measure.

For fixed endpoints and proper-time parametrization of the unvaried trajectory, variation gives $\delta S=m\int g(u,\nabla_u\delta x)d\tau=-m\int g(\nabla_u u,\delta x)d\tau$. Metric compatibility and the torsion-free interchange of the two derivatives give the first equality. Thus $\nabla_u u=0$ for $m>0$. The cancellation of the mass is exact in this point-probe action. A curvature-dependent internal energy would change the input, as acknowledged by the minimal class at [G, 7266].

## Algebraic channel through a transported phase gradient

If a smooth massive phase $S$ obeys the calibrated eikonal equation $p_a p^a=-m^2c^2$ with $p=dS$ and constant $m$, then $\nabla_a p_b=\nabla_b p_a$ and $p^a\nabla_a p_b=\nabla_b(p^a p_a)/2=0$. With $p^a=mu^a$ this gives the same trajectory wherever a smooth branch exists. At intersecting rays separate branches must be used. For any Killing vector $K$, the derivative of $K_a p^a$ along the flow is $p^a p^b\nabla_{(a}K_{b)}=0$. A time-translation symmetry conserves the corresponding energy and a rotation conserves its angular momentum. A general curved background need not possess such global symmetries.

In the flat scalar wave representation the positive energy $E(p)$ of §12 gives $U_t f(p)=e^{-itE(p)/\hbar}f(p)$. Its inverse and group law follow by multiplication. Dominated convergence gives strong continuity. The difference quotient is bounded pointwise by $E(p)|f(p)|/\hbar$ and converges in norm when $Ef\in L^2$. Conversely if the quotient converges in norm, Fatou's lemma bounds $\|Ef\|_2$ by the limit norm times $\hbar$. This establishes the exact generator domain. It is the concrete content of Stone's correspondence here. It does not infer arbitrary interacting Hamiltonians from the clock frequency.

# What has been unified?

**A single experimental sequence.** Prepare two coherent copies of the same localized source. Translate the second by $d$ and retain a label. Resolve a narrow outgoing band and calibrate its angular law. Use that law, unchanged, to predict the characteristic function of a displacement, the full complex fringe and, for the specified pure pair, the Schmidt spectrum and the optimized Bell value. Deliberately erase direction coherence and repeat. Independently rerandomize directions during transport, then repeat with a persistent direction. Finally compare uniform emission weighting with calibrated uniform area weighting on a small curved cut. These comparisons test different parts of the programme, even when the free front is identical.

## Results that follow together

**Boundary and volume.** The envelope follows the null characteristic. A randomized pair of secondary fronts fills a shell. A coherently weighted family can reconstruct a sharp wave. The envelope, the support and the wave solution answer three different questions about the same physical construction.

**Quantum mechanics.** Changing the source position supplies the relative phase in an explicit radiation geometry. Spherical transport and lossless splitting constrain the response exponent by distinct physical tests. The bipartite state then determines its own entropy and Bell maximum. Neither a common past alone nor the entropy of one observed fringe identifies the global state.

**Gravity.** A normalized angular law discards the absolute area but retains a curvature dipole and quadrupole when sampled by area. Absolute focusing supplies the missing monopole. The field equation needs a source rule. The algebraic proof in §22 shows exactly when the contracted Bianchi identity suffices to fix the relative coefficients. The geometric proof uses the thermodynamic relation on every equilibrium pencil instead.

**Thermodynamics.** The retained translation is reversible. At each fresh step, losing direction raises positional entropy by exactly the information shared with that step. Preserving the past can change the sign. The oriented expansion gives a sequence of new cuts on which this distinction can be made. A thermodynamic arrow for reduced states also depends on preparation and access.

## How far does this answer the foundational question?

The common sphere supplies a kinematic and spectral architecture with exact links among observables. The strongest simplification here is the replacement of independently selected response functions by one measured angular law and a phase fixed by a source displacement. A second simplification is the replacement of a Gaussian limiting argument for the sign of entropy change by a finite-step identity.

There is no established proof here that the complete material action, an individually realized registration or a unitary Fock implementation for an arbitrary dynamical spacetime follows from the front clauses alone. For example, independently squeezing countably many orthogonal packets with creation coefficient $1/\sqrt j$ and annihilation coefficient $\sqrt{1+1/j}$ preserves the canonical commutators but fails the square-summability criterion [Sh]. Choosing packet frequencies below $2^{-j}\omega_0$ even gives a finite total mean energy. This is a limitation on the inference from kinematics. It does not decide a particular star's scattering map.

The constructive question that survives these controls is whether the same preparation and angular measure pass the several tests without recalibration. That question can be answered by physics.

# Three checks on the limits of the calculus

Earlier work on the Sphere Operator raised three stronger claims. The following calculations record their shortest useful forms so that a test of the common calculus is not mistaken for a proof of a more general proposition.

**Matter.** The timelike action of §23 fixes the coefficient of both kinetic and potential terms. In a weak static field $d\tau/dt=1+\Phi/c^2-v^2/(2c^2)+O(c^{-4})$ for fixed $\Phi,v$. Thus $-mc^2d\tau/dt=-mc^2+mv^2/2-m\Phi+O(c^{-2})$. The algebraic mass shell gives the same coefficients by expanding $E=\sqrt{(-g_{00})(m^2c^4+c^2g^{ij}p_i p_j)}$ for static dimensionless $g_{00}=-(1+2\Phi/c^2)$ and $g^{ij}=\delta^{ij}+O(c^{-2})$. A scalar term $\xi R\phi^2$ in a matter action changes the zeroth-order field equation without changing its principal symbol $g^{ab}k_a k_b$ or the flat mass. The equality of the leading masses does not exclude every curvature coupling.

**One site.** On one absorbing cut let $P$ be the positive fraction of a realized radiation transfer deposited by direction. If the total energy $E>0$ and the counted radial momentum is $\mathbf p=(E/c)\int n\,dP$, then
$$
1-\frac{c^2|\mathbf p|^2}{E^2}
=\frac12\iint |n-m|^2dP(n)dP(m)
=\sum_i\operatorname{Var}_P(n_i).
$$
Expand the square to obtain both forms. A null total transfer forces all three variances to vanish, so the deposit is on a single generator. This conclusion requires complete radial accounting within a trial. A null front alone allows equal opposite deposits. Conversely the isometry of §18 supplies the record distribution without requiring a deterministic selector.

**Quantum fields.** Let $\beta$ be the creation block of a bounded invertible bosonic symplectic scattering transformation and $b_j(\omega)$ its columns in a complete packet basis, at positive frequency with all channels included. Define the continued energy $E(s)=\sum_j\int_0^\infty\hbar\omega e^{-2s\omega}\|b_j(\omega)\|^2d\omega$. Nonnegative integration gives exactly
$$
2\int_0^\infty E(s)\,ds=\hbar\sum_j\|b_j\|^2.
$$
The radial calculation integrates the same loss along $z=cs$ using $2\omega s=4\pi z/\lambda$. The frequency calculation cancels the factor $\omega$ by integrating the exponential. By [Sh] finiteness is the ordinary vacuum Fock implementation criterion. These are two evaluations of a common spectral integral. No physical loss of real-time energy under free propagation is implied. At [G, 14656–14664 and 14702] commutator preservation alone does not prove the sum finite. The level of generality matters. If there are only finitely many modes the sum is finite automatically. An instantaneous bound on horizon modes need not bound a complete history. Section 24 tests this inference without claiming to model the actual star.

# From the moving apex to an amplitude space

The phase of a crest changes by $2\pi$ in one wavelength. Moving its origin by $d$ at fixed frequency changes the outgoing phase in direction $n$ by $-kn\cdot d$, with $k=2\pi/\lambda$. Section 15 gives the finite-distance error for matched scalar point emitters. Can the Hilbert space of these profiles itself be constructed from the physical comparison? This asks less than the reconstruction of every quantum system and gives more than the assignment of a convenient norm.

## Geometric channel through angular profiles

Keep a single positive frequency, a scalar channel and a calibrated source frame. Place a source at each allowed apex $a$ and write $u_a(n)=e^{-ikn\cdot a}$. Compare two by the forward–conjugate angular average of [Q, 40712–40754 and 40824 ff.]. The result is
$$
K(a,b)=\int\overline{u_a}u_b\,d\mu=\mathrm{sinc}(k|a-b|).
$$
For finitely many complex coefficients $z_i$, the form $\sum_{ij}\bar z_i K(a_i,a_j)z_j$ is the integral of $|\sum_i z_i u_{a_i}|^2$ and is nonnegative. The comparison therefore defines a positive geometry of coherent differences. The physical reading of this form as counts is addressed separately in §27.

In fact the span is dense on the entire angular cut. If $f\in L^2(\mu)$ is orthogonal to every $u_a$ for $a$ in an open ball, the transform $\int\bar f(n)e^{-ikn\cdot a}d\mu$ vanishes there. Differentiate at the ball centre $a_0$ in all coordinate directions. Compact angular support and $f\in L^1(\mu)$ justify every derivative. Each monomial moment of $\bar f(n)u_{a_0}(n)$ vanishes since $k\ne0$. Polynomial restrictions contain the constants, separate points and are closed under complex conjugation. Uniform polynomial approximation on the sphere and density of continuous functions in $L^2$ give $f=0$. Thus a movable apex in even a small open region generates a dense set by coherent linear combination. This density assertion supplies no bound on the amplitudes or precision needed to synthesize a chosen profile.

## Algebraic channel through the orbit of one crest

Form finite sums of formal source symbols $[a]$, pair them by $K$ and quotient out vectors of zero norm. Such vectors pair to zero with every vector by positivity applied to a complex two-term combination. Complete the resulting inner-product space. Translation $[a]\mapsto[a+d]$ preserves $K$ and has inverse translation by $-d$. Continuity follows on each symbol from the squared distance $2[1-\mathrm{sinc}(k|d|)]$, then on the completion by density and isometry. The map $[a]\mapsto u_a$ preserves the form and is onto after completion by the preceding proof. Any other realization with this same Gram function and dense source span is unitarily equivalent by matching finite sums.

The two constructions meet in the forward–conjugate comparison. A separate postulate fixing the dimension or the entire angular basis is unnecessary. Phase-coherent addition, a comparison law and the scalar sector remain specified. The result does not identify every quantum state with a scalar angular wave.

# Recovering the quadratic reading in the opposite order

QM Lemma 15.1A [Q, 24700–24726] derives the parallelogram law from the forward–conjugate pairing. Lemma 36.13 [Q, 40712–40754] states the natural-pairing condition explicitly. We ask whether the intensity law can be obtained before equipping the profiles with that pairing. In the following scalar sector it can.

## Geometric channel through propagation before counting

Specify a linear, local, homogeneous and isotropic scalar wave evolution with a constant-coefficient second-order equation, no preferred inertial frame and no mass or attenuation. Section 34 gives the operator classification in this class. For a spherical scalar solution $f(r,t)$ the radial identity
$$
(\partial_t^2-c^2\partial_r^2)(rf)=r(\partial_t^2-c^2\Delta)f
$$
follows by expanding the derivatives. Factoring the operator on the left as two characteristic derivatives gives an outgoing pulse $r f=F(t-r/c)$ when the incoming branch is absent. Thus the amplitude dilution $1/r$ follows without first conserving a square.

For a fixed pencil count all arrivals over the translated pulse window. Identical calibrated, phase-insensitive local detectors have response $w(|f|)$ per area per time. Suppose a transparent propagation region leaves that complete pencil count unchanged for each trial preparation in the comparison family, as in QM Theorem 15.1F. Constant-envelope intervals of equal retarded length, or comparison of arbitrarily short corresponding windows, give $s^2w(z/s)=w(z)$. By §16 the response is $Cz^2$ on each connected accessible range. Integrating simple profiles gives the summed count, and polarization recovers the pairing. For the convention conjugate-linear in the first slot and normalized quadratic count $N$,
$$
4\langle f,g\rangle=N(f+g)-N(f-g)-iN(f+ig)+iN(f-ig).
$$
Expanding the squares proves the identity. This route does not start by declaring that detector response is a rank-two pairing.

## Algebraic channel through coherent conservation

Take two indistinguishable scalar inputs to a balanced mixer. Its outputs are $(x+y)/\sqrt2,(x-y)/\sqrt2$. If counts add at separate ports and total counts are unchanged for arbitrary complex inputs, putting $y=0$ gives $2w(x/\sqrt2)=w(x)$ with zero dark counts. Substitution back gives the parallelogram law for $w$. Phase insensitivity makes it radial. For nonnegative real $a,b$, place the input phasors in quadrature, $x=\sqrt a$, $y=i\sqrt b$. Both sum and difference have squared modulus $a+b$. The law then gives $w(\sqrt{a+b})=w(\sqrt a)+w(\sqrt b)$. Nonnegative additivity yields linearity in intensity by rational subdivision and monotonicity. Only a balanced mixer with controllable inputs is required, instead of all splitter ratios in §12.

**Dependency test.** The geometric proof uses transparent transport of counts and the outgoing scalar dynamics. The algebraic proof uses linear superposition and conservation at one calibrated mixer. The isotropic front fixes the comparison geometry. A nonlinear detector with response $|z|^4$ respects phase and rotations and fails both count tests. These physical comparisons have content beyond the description of a crest.

# Which quantum preparations can be derived?

This section returns to the common emission in T17 and T18 [Q, 30938–31010 and 34294–34308]. A sphere supports all directions at once. The first question is whether every way of populating it is equivalent to a single coherent scalar crest.

## From two sources to the two factors

**Geometric channel.** In a resolved two-alternative experiment there are two copies of the angular domain. The norm of a joint profile $(f_0,f_1)$ is the sum of counts on disjoint alternatives, $\int(|f_0|^2+|f_1|^2)d\mu$. This uses §27. Identifying equal angular coordinates by a common frame, the profile is exactly the two-component field $|0\rangle f_0(n)+|1\rangle f_1(n)$. The identification preserves norms and every square-integrable pair is attained. Thus the kinematic space is $\mathbb C^2\otimes L^2(S^2,\mu)$, with no separate dimension ansatz for the direction register. A physical label and the capacity to recombine its alternatives are essential.

**Algebraic channel.** Let $E_{ij}$ denote reversible path matrix units in the sense that $E_{ij}^*=E_{ji}$, $E_{ij}E_{kl}=\delta_{jk}E_{il}$ and $E_{00}+E_{11}=I$. The off-diagonal units are partial isometries. Put $\mathcal K=E_{00}\mathcal H$. Map $|i\rangle\otimes f$ to $E_{i0}f$. Inner products agree because $E_{0i}E_{j0}=\delta_{ij}E_{00}$. Every vector $v$ is the image of $\sum_i|i\rangle\otimes E_{0i}v$. An operator commuting with the units acts on both copies by the same restriction to $\mathcal K$, by moving it through each $E_{i0}$. Thus two equivalent coherent paths and a common direction readout already give the factorization used in §4. This is a representation of the chosen apparatus, not a general proof of spatial subsystem factorization in field theory.

## Removing the equal-amplitude assumption

An operation exchanging the two calibrated paths leaves their marginal weights equal in any exchange-invariant preparation. The sum is one, giving $p=1/2$. Equivalently the expectation of $Z$ vanishes because conjugation by the exchange $X$ sends $Z$ to $-Z$. For unequal paths the identity of §18 already measures the correction.

**What remains of purity.** For a calibrated two-path input with weights $p,1-p$ and coherence $z$, positivity gives $|z|^2\le p(1-p)$. At zero displacement the fringe is $2|z|$. For $0<p<1$ saturation is equivalent to zero determinant and hence to a pure path state. A pure marginal forces any joint state to be supported on that ray times the remaining space, since the orthogonal projector has zero expectation and positivity kills its cross blocks. This removes any prior path correlations. It does not certify purity of the remaining space. The same pure path input and a diagonal angular mixture can reproduce the translated fringe of §6. Purity of the angular mode needs its own preparation or test.

## A singlet test that does not assume a pure joint state

At [Q, 30938–31010 and 34294–34308] the joint crest is the carrier of the correlation. The spin example of §17 assumed a pure invariant vector in the algebraic proof and a bilinear response in the geometric one. How much of this can be recovered from what actually leaves a spinless apex?

**Geometric channel through the angular-momentum budget.** Resolve the outgoing state into two spin-half systems. Use units of $\hbar$ and write $\mathbf S_1,\mathbf S_2$ for their spins. Suppose the source is in a total-angular-momentum-zero sector and conservation transfers that entire zero sector to the spin pair. This holds for a rotation-intertwining transition out of a scalar state if all other final degrees of freedom transform trivially, for example in a specified zero-orbital channel with no angular momentum left in the source. Indeed if $V$ intertwines the rotations and $U_{\mathrm{in}}(R)v=v$, then $U_{\mathrm{out}}(R)Vv=Vv$. Differentiation annihilates the output with each total generator. In particular
$$
0=\langle(\mathbf S_1+\mathbf S_2)^2\rangle
=\tfrac32+2\langle\mathbf S_1\cdot\mathbf S_2\rangle .
$$
Here each spin square is $3/4$ from the Pauli matrices. The tensor of correlations of $2S_{1i}$ and $2S_{2j}$ is rotation-invariant and so scalar by §17. Its trace is $-3$, fixing it to $-I$. The one-spin means are invariant vectors and vanish. The entire binary law follows. The angular dependence now comes from calibrated spin components and angular-momentum transfer rather than a separately fitted overlap.

**Algebraic channel through two calibrated axes.** Allow an arbitrary mixed two-qubit density $\rho$. Suppose measurements on matching $x$ axes and on matching $z$ axes are perfectly anticorrelated. Then $P_x=(I-X\otimes X)/2$ and $P_z=(I-Z\otimes Z)/2$ each have expectation one. They commute because exchanging the Pauli factors gives two minus signs. The range of $P_z$ is spanned by $|01\rangle,|10\rangle$. Within that plane $X\otimes X$ exchanges these vectors. The common range is therefore precisely the line through $(|01\rangle-|10\rangle)/\sqrt2$. Positivity forces $\rho$ onto that line, proving purity without a separate purity assumption. With equal-sign error probabilities $\epsilon_x,\epsilon_z$, the commuting-projection inequality $I-P_xP_z\le(I-P_x)+(I-P_z)$ gives
$$
\langle\mathrm{singlet}|\rho|\mathrm{singlet}\rangle\ge1-\epsilon_x-\epsilon_z .
$$
This is a test with trusted axis calibrations. Two uncharacterized classical boxes could simply return opposite signs.

**Why the zero sector matters.** A rotationally invariant mixture of the three triplet states has zero mean spin vector and total spin square two. Its paired Pauli correlation is $+a\cdot b/3$, since the same trace formula gives trace one. Thus vanishing mean angular momentum and symmetry of a mixed state are weaker than transfer of the zero sector. The scalar geometry of an emission must not silently eliminate orbital or residual source angular momentum.

# The wave amplitude and the area of the same pencil

[G, 16545–16571] compares probability weight, area and gravitational mode counting. To compare measures on different spaces one needs the map between them. Here it is the map taking an emission direction to the point reached on the cut. Work before a caustic, in a smooth patch where this map is one-to-one and the optical area Jacobian is positive. Write
$$
dA=J_r(n)d\Omega,\qquad A_r=\int J_r d\Omega,\qquad
d\mu=\frac{d\Omega}{4\pi},\qquad dp_r=\frac{J_r\,d\Omega}{A_r}.
$$
Use full coverage or the same calibrated aperture on both sides. The displayed factors $4\pi$ refer to full coverage.

## Geometric channel through the same rays

Emit a normalized isotropic pulse. A small pencil carries fraction $d\mu$, and the physical area reached is $J_r d\Omega$. If it loses no quanta, the count per physical area integrated over the pulse is $I_r=1/(4\pi J_r)$. Thus
$$
\frac{dp_r}{d\mu}=\frac{4\pi J_r}{A_r}
=\frac{I_r^{-1}}{\langle I_r^{-1}\rangle_\mu}.
$$
All factors of an unknown common source strength cancel in the ratio. This derives area weighting by reweighting observed directions with the inverse fluence. No auxiliary source of uniformly distributed physical-area samples is required. Local fluence per physical area is an essential measurement. A list of directions alone does not provide it.

## Algebraic channel through phase transport

For a massless scalar satisfying $\Box_g\phi=0$, insert $\phi=a\,e^{iS/\epsilon}$ with slowly varying leading amplitude $a$ and real phase $S$. Multiplication by the inverse exponential gives exactly
$$
\Box_g a+\frac{i}{\epsilon}(2k^b\nabla_b a+a\nabla_b k^b)
-\frac{a}{\epsilon^2}k^b k_b,\qquad k_b=\nabla_b S .
$$
At leading and transport orders the eikonal and amplitude equations follow. Since $k$ is a gradient, $k^b\nabla_b k_a=\nabla_a(k^2)/2=0$. Multiplication of the transport equation by $\bar a$ and addition of its conjugate gives $\nabla_b(|a|^2k^b)=0$. In the divergence, the two longitudinal terms in a null frame vanish by affine propagation and the null norm. The transverse trace is $\partial_r\log J_r$ with the common affine normalization. Hence $\partial_r(J_r|a|^2)=0$. Isotropic initial strength fixes the constant on each generator to the same value. Integrating over the same emitted pulse labels gives the first formula.

This second calculation is a geometric-optics limit. Finite wavelengths, diffraction, absorption, multiple images and frequency-dependent efficiencies can change the inverse-fluence rule. The first calculation is exact for conserved pencil counts. Using energy per arrival time in place of integrated count would require redshift and time-window corrections. The full principle's phase and wavelength are used in distinguishing these regimes.

# A single comparison for area, coherence and entropy

What can a matched pair of detectors read without a new freely chosen phase function? Write $w=dp_r/d\mu>0$, so $\int w\,d\mu=1$. A normalized scalar mode uniform per emitted angle is represented by $1$ in $L^2(\mu)$. A mode uniform in amplitude per physical area on the cut, pulled back with the square root of the Jacobian, has modulus $\sqrt w$. Coherent comparison of these two modes is an additional experimental operation. Numerical reweighting of intensities alone cannot produce the superposition.

## Geometric channel through resolution of the cut

On a partition with probabilities $p_i$ and $\mu_i$, the normalized amplitude vectors have entries $\sqrt{p_i}$ and $\sqrt{\mu_i}$. Their aligned overlap is $\sum_i\sqrt{p_i\mu_i}$. Under refinements of mesh tending to zero on a smooth positive cut, each ratio $p_i/\mu_i$ lies between the minimum and maximum of $w$ in the cell. Uniform continuity gives the limit
$$
\mathcal V_*=\int\sqrt{w}\,d\mu,\qquad
1-\mathcal V_*=\tfrac12\int(\sqrt{w}-1)^2d\mu .
$$
The latter is obtained by expanding the square. It vanishes exactly when normalized area and normalized emission agree.

## Algebraic channel through the transfer of amplitudes

For the cut map $X_r$, send a profile $f\in L^2(dA/A_r)$ to $\sqrt w\,f(X_r(n))$ in $L^2(\mu)$. Substitution in the integral proves isometry. Division by $\sqrt w$ and the inverse chart give surjectivity. This is the unique positive local multiplier preserving the two norms for the given chart, since testing all patch indicators fixes its square. An extra phase cannot increase the modulus of the cross integral by the triangle inequality. Thus the maximal aligned fringe is exactly $\mathcal V_*$, and a balanced pure two-path comparison has linear entropy $(1-\mathcal V_*^2)/2$ by §4. The multiplier is fixed by the measured Jacobian, up to phase if positivity is dropped.

## An exact bound without weak curvature

For the relative entropy $D(p_r\Vert\mu)=\int w\log w\,d\mu$, apply concavity of the logarithm to $\mathbb E_{p_r} w^{-1/2}=\mathcal V_*$. Then
$$
D(p_r\Vert\mu)\ \ge\ -2\log\mathcal V_*\ \ge\ 1-\mathcal V_*^2 .
$$
The same bound holds in the other order by applying the argument to $1/w$. This is a directed statistical distinction between aperture conventions. It is not heat production. For the finite partition, forgetting cells cannot increase $D$ because $x\log x$ is convex. It cannot decrease the aligned overlap because square root is concave. Thus the finite detector underestimates the distinction in both readings, with convergence under the smooth refinement above.

# Recovering an information coefficient from curvature

In §9 the area law of a small affine cut gave
$$
w=1+\delta,\quad
\delta=-\frac{r^2}{6}F_0+O(r^3),\qquad
F_0=2b\cdot n+Q_{ij}n_i n_j ,
$$
where $b_i=R_{0i}$ and $Q$ is the trace-free spatial part of Ricci. The mean of $\delta$ is exactly zero. Uniform error control follows from smoothness on the compact angular family prior to caustics.

## Geometric channel through variation in area

Expand $(1+x)\log(1+x)=x+x^2/2+O(x^3)$ and $\sqrt{1+x}=1+x/2-x^2/8+O(x^3)$. The remainders are bounded by a constant times $|x|^3$ on $|x|\le1/2$. Thus
$$
D=\tfrac12\langle\delta^2\rangle_\mu+O(r^6),\qquad
1-\mathcal V_*^2=\tfrac14\langle\delta^2\rangle_\mu+O(r^6).
$$
The odd cross term integrates to zero. The second and fourth angular moments give $\langle F_0^2\rangle_\mu=4|b|^2/3+2\operatorname{tr}(Q^2)/15$. Substitution yields
$$
D=2(1-\mathcal V_*^2)+O(r^6)
=r^4\left[\frac{|b|^2}{54}+\frac{\operatorname{tr}(Q^2)}{540}\right]+O(r^5).
$$
The extra order in the first equality comes from cancellation of the entire quadratic contribution, even when the third-order distortion of the cut is unknown.

## Algebraic channel through measured angular moments

Write $m=\mathbb E_{p_r}n$ and $C=\mathbb E_{p_r}(nn^T)-I/3$. For any normalized smooth weight the orthogonal projection of $\delta$ on the dipoles and trace-free quadratics is
$$
P\delta=3m\cdot n+\tfrac{15}{2}n^TCn .
$$
Pairing with each $n_i$ and $n_i n_j-\delta_{ij}/3$ verifies the formula by the same moment integrals. Its squared norm is $3|m|^2+(15/2)\operatorname{tr}C^2$. Since the leading distortion of this cut lies in precisely that space, the squared omitted norm is $O(r^6)$. Consequently
$$
D=\tfrac32|m|^2+\tfrac{15}{4}\operatorname{tr}(C^2)+O(r^6).
$$
By differentiating $\chi(\xi)=\int e^{i\xi\cdot n}dp_r$, these moments are $-i\nabla\chi(0)$ and $-\nabla^2\chi(0)-I/3$. This gives the same leading entropy by angular phase scans without separately fitting curvature.

**Control.** An isotropic change $J_r(n)\mapsto c_r J_r(n)$ with positive $c_r$ cancels exactly. Higher harmonics in the aperture at order $r^2$ would produce an omitted squared norm of order $r^4$. Their presence is a failure of the small-cut model or the sampling protocol. The angular entropy cannot measure a uniform horizon-area change.

# When does a new apex erase the previous direction?

The original random-flight argument [T, 1050–1098] asks for independence at successive apex events. Section 19 characterizes it through conditional caps. Here we replace the abstract independence statement with two physical tests of the secondary emitter. They are stronger than the isotropy of the observed intensity alone.

## Geometric channel through the state of the new emitter

Assume that all information relevant to angular emission at the new apex is a scalar state $s$ in its rest frame, possibly a function of the entire recorded history. The local emission rule is rotationally covariant and observes no externally retained axis, polarization or vector. For every rotation $U$ and aperture $B$ the conditional rule then obeys
$$
K(s,UB)=K(U^{-1}s,B)=K(s,B).
$$
By the cap proof in §1, $K(s,\cdot)=\mu$ for each $s$ with unit emission probability, or conditional on emission when only its rate depends on $s$. For a sequence indexed by emitted events this proves the product law of directions by iterated conditioning. The interval lengths may still be correlated or dependent on prior directions. For a fixed flight duration in a common frame this recovers the independent spherical walk of §8. Relative boosts between emitters require the corresponding aberration transformations. The claim is local to their calibrated frames.

## Algebraic channel through pure secondary modes

Let $\mathcal H=L^2(S^2,\mu)$ and let a normalized outgoing scalar mode have a rotation-invariant ray. Each rotation acts on this ray by a phase, and the phases form a character. A rotation is conjugate to its inverse by a half-turn reversing its axis. A character is invariant under conjugation, so its value equals its inverse. As each rotation has a square root, all character values are one. Averaging over rotations sends a square-integrable function to its angular mean. Hence the normalized invariant vector is the constant profile up to one phase.

Even if the emitter was entangled with earlier records, a pure marginal of this outgoing register forces a product. Indeed put $P=|1\rangle\langle1|$ for the constant mode. A positive joint density $\rho$ with $\operatorname{Tr}[\rho((I-P)\otimes I)]=0$ satisfies $((I-P)\otimes I)\rho^{1/2}=0$, since the squared Hilbert–Schmidt norm is zero. Its support lies in $P\otimes I$ and it is $P\otimes\sigma$. Joint angle measurements therefore factor. Applying this successively to distinct retained outgoing registers yields the independent directions. A single ideal projection test onto the constant mode with success probability one is sufficient. A uniform angular histogram by itself is weaker.

**Where the memory went.** A reversible operation cannot map two orthogonal inputs to the same pure outgoing state with the same remaining state. Inner products would change from zero to one. The isometry $v\mapsto 1\otimes v$ exhibits a reset that leaves all old information in a separate register. This is a physical form of conservation–dissipation duality. To justify a fresh secondary front, the programme must specify what is left behind or why the scalar emission rule applies. Neither global rotation covariance nor the location of a new apex excludes directional memory.

# Entropy without assuming a Gaussian or a Poisson clock

[T, 6028] uses weighted refinement of a spherical partition. There are two questions. What entropy does refinement select, and how much temporal independence is required for its increase? The answers use different physical statements.

## An additive information scale on cells

A uniform solid-angle coordinate $u=(1+n_z)/2$ on the unit cut is uniform on $[0,1]$. Intervals on this coordinate realize every finite list of cell probabilities in the continuum model. Thus equal-area subdivisions have a concrete implementation. If the information $I(p)$ in finding an event of probability $p>0$ is nonincreasing in $p$ and adds for successive independent cuts, then $I(pq)=I(p)+I(q)$. The function $I(e^{-x})$ is monotone additive for $x\ge0$ and hence equals $Kx$ by integer, rational and monotone real approximation. Averaging gives $H=-K\sum p_i\log p_i$ with $K$ setting units. For a refinement $p_{ij}=p_i q_{j|i}$ the logarithm splits, giving $H(p_{ij})=H(p_i)+\sum p_i H(q_{\cdot|i})$.

Conversely assume symmetry of labels, continuity including deletion of zero-probability cells, weighted grouping and monotonicity of the equal-cell value $h(N)$. Grouping equal cells gives $h(mn)=h(m)+h(n)$. For $n>1$ choose $j$ with $2^j\le n^k<2^{j+1}$. Dividing $j h(2)\le k h(n)\le(j+1)h(2)$ by $k$ and taking $k\to\infty$ gives $h(n)=h(2)\log n/\log2$. Grouping $N$ equal cells into blocks of sizes $N_i$ gives $H=h(N)-\sum(N_i/N)h(N_i)$, and continuity extends from rational probabilities. This proof uses an ideal continuum or arbitrarily fine comparisons. A hard finite cell cutoff alone does not justify taking that limit. Geometric divisibility makes the tests possible. The information additivity or the grouping prescription assigns their meaning.

## A weaker condition for entropy growth

Let the next position be sampled by a Markov kernel $K(x,dy)$ on a periodic box with normalized volume $m$. Require volume balance $\int m(dx)K(x,dy)=m(dy)$. Direction may depend on position. The joint reference law $m(dx)K(x,dy)$ has both marginals $m$. Given an initial density $f$ relative to $m$, the final density is $g(y)=\mathbb E_m[f(X)\mid Y=y]$ under that law. Jensen gives $\int g\log g\,dm\le\int f\log f\,dm$. Equivalently their difference is the nonnegative integral of $f(x)\log[f(x)/g(y)]$ against the joint reference law. Equality requires constancy of $f$ on almost every conditional incoming ensemble, by strict convexity.

For a geometric realization choose with fixed probabilities among volume-preserving displacements or rotations of the periodic domain that preserve its lattice. Each pushforward preserves entropy, and concavity gives the same inequality for their mixture. For example a shear $x\mapsto x+R(\cos kz,\sin kz,0)$ with periodic $k$ has determinant one and fixed step length. Mixing the two shear signs is volume balanced and depends on position. Thus independent isotropic increments are unnecessary for the sign. They remain relevant to the particular sinc kernel and the numerical diffusion coefficient.

# Which scalar dynamics is forced by the crest?

The original QM argument [Q, 13128–13135, 13173–13180 and 19689 ff.] selects a Lorentz-covariant mass shell. There is a useful distinction between selecting the propagating branch and selecting the full off-shell field equation. We can avoid assuming second differential order for the first task.

## Geometric channel through the phase clock

Take $x^0=ct$, signature $(-,+,+,+)$ and phase $\varphi=(\mathbf p\cdot\mathbf x-Et)/\hbar$. Its gradient is a covector if the phase is scalar. A future generator carries constant phase along the monochromatic crest. For longitudinal momentum with wavelength $\lambda$, $E=c|\mathbf p|$ and $|\mathbf p|=h/\lambda$. For a massive clock use the rest wavelength of the full principle, $\lambda_C=h/(mc)$. The rest gradient is $(-mc,0,0,0)/\hbar$. Boosting it gives $E=\gamma_v mc^2$, $\mathbf p=\gamma_v m\mathbf v$ and $E^2=c^2|\mathbf p|^2+m^2c^4$. This uses a common phase comparison between inertial frames.

On any smooth linear superposition of the corresponding plane waves with compact momentum support, differentiation under the integral now gives
$$
(\Box-m^2c^2/\hbar^2)\psi=0,\qquad
\Box=-c^{-2}\partial_t^2+\Delta .
$$
The result holds distributionally by a limit of such superpositions when the limit exists. No differential order was presumed in verifying the common equation. Positive frequency additionally chooses $i\hbar\partial_t\psi=E(-i\hbar\nabla)\psi$ on the domain of §23. It excludes the opposite branch which also solves the second-order equation. The calculation constructs a solution class and does not assert that every physical field is in it.

## Algebraic channel through a local operator

Let a scalar operator be linear, translation invariant and differential of order at most two. Constant coefficients follow by translating test functions with arbitrary prescribed jets. Derivatives commute, so its second-order coefficient is symmetric. Rotation invariance leaves a pure time second derivative and a multiple of the spatial Laplacian. The first-order coefficient must be a Lorentz-invariant vector. Rotation leaves only its time component and a nontrivial boost forces this to vanish. Boost a purely temporal covector $(u,0)$ to $(u\cosh\eta,u\sinh\eta,0,0)$. Equality of the two quadratic symbols for every rapidity $\eta$ forces opposite time and spatial coefficients. The operator is $A\Box+B$, and annihilation of the calibrated branch fixes $B/A=-m^2c^2/\hbar^2$ for $A\ne0$.

**A test of uniqueness.** The product $(\Box-m^2c^2/\hbar^2)(\Box-M^2c^2/\hbar^2)$ admits the original branch and has the same characteristic cone, with multiplicity two. It also admits another branch for $M\ne m$. The branch inference survives an enlargement of the dynamics. Uniqueness of the dynamics does not. On curved backgrounds even a second-order operator can contain the additional term $\xi R$ of §25.

# Recovering the horizon coefficient without counting it twice

We follow the separation in [G, Theorem 10.6.1, Remark 10.6.1.2 and Theorem 10.7.1, 10214–10249]. The horizon argument uses entropy per physical area. The finite angular relative entropy of §31 is dimensionless and loses every uniform area factor. It cannot supply that coefficient. We now isolate which part of the calibration actually follows by matching the two gravitational readings.

## Geometric channel through boost closure and focusing

A uniformly accelerated worldline in the local flat comparison has
$$
X^0=(c^2/a)\sinh(a\tau/c),\qquad
X^1=(c^2/a)\cosh(a\tau/c).
$$
Its tangent has squared norm $-c^2$ and its acceleration has norm $a$ by differentiation. Continuing $\tau$ to $-i\tau_E$ gives an ordinary circle with angular rate $a/c$ and least positive period $2\pi c/a$. Identifying that period with $\hbar/(k_B T)$ yields $T_U=\hbar a/(2\pi c k_B)$. The state argument for the identification is distinct from the circle.

In units $c=1$, the equilibrium-pencil comparison of §11 gives $\gamma=2\pi k_B/(\hbar\eta)$. If a positively oriented generator is rescaled by $\alpha>0$ and the affine parameter by $1/\alpha$, the integrals $\int\lambda R_{kk}d\lambda$ and $\int\lambda T_{kk}d\lambda$ are individually unchanged. The generator normalization is therefore no independent fit. The common coefficient presupposes an entropy-density law and the local equilibrium heat identification for all pencils.

## Algebraic channel through the thermal clock and the Newtonian scale

For a Gibbs state $\rho=e^{-\beta H}/Z$ in a finite spectral space and $A(t)=e^{itH/\hbar}Ae^{-itH/\hbar}$, one has $A(t-i\hbar\beta)=e^{\beta H}A(t)e^{-\beta H}$. Consequently
$$
\operatorname{Tr}(\rho A(t-i\hbar\beta)B)
=\operatorname{Tr}(\rho B A(t))
$$
by cyclicity. The imaginary shift exchanges the order of the two factors. The thermal reading requires this boundary relation and the relevant analyticity, not merely repetition of a coordinate angle. The calculation explains the conversion scale. It is not a proof that every field state on every horizon is thermal.

The contraction argument of §22 independently gives $\gamma=8\pi G$ in these units upon Newtonian calibration. Matching the descriptions yields $\eta=k_B/(4\hbar G)$, or $\eta=k_B c^3/(4\hbar G)$ after restoring units. Equivalently $\sigma=1/4$ in $\eta=\sigma k_B/\ell_P^2$. A separate fit of $\sigma$ is unnecessary when both readings use the same measured gravitational strength. This inference cannot then serve as an independent prediction of that same strength. The cell count $A/\ell_P^2$ alone fixes a scaling. For example independent cells with $g$ equally weighted states give entropy $k_B(A/\ell_P^2)\log g$ by multiplication of counts, showing where the entropy assigned per cell enters.

# Which assumptions have actually been removed?

**Quantum preparation.** A movable apex and a calibrated forward–conjugate comparison generate the complete fixed-frequency scalar angular space by closure (§26). The radial wave calculation and a transported count supply the comparison without initially postulating a quadratic Hilbert norm. A single balanced mixer supplies an alternative calibration (§27). The two equivalent labelled copies generate the two-path tensor factor. Exchange symmetry fixes equal weights, while the biased formula works without that symmetry (§28). Rotational invariance of a pure scalar ray forces the constant angular mode (§32). A rotationally invariant mixed state can still populate higher angular modes. The normalized projector onto the three dipole functions $\sqrt3\,n_i$ has uniform angular count density because $\sum_i3n_i^2/3=1$, although its rank is three. This is a direct control on the purity premise.

**Gravity and the angular measure.** Inverse fluence determines the normalized physical-area distribution of a lossless congruence. It removes a separate area-sampling distribution when calibrated local fluence is available (§29). The positive norm-preserving transfer between the two measured spaces is uniquely fixed. Its aligned visibility, the information distance and the observed dipole and quadrupole obey the same leading law (§§30–31). Absolute area and the metric multiple invisible to null directions remain separate. A shared coupling calibration removes an independent coefficient only after the source and heat laws have been specified (§35).

**Transport and entropy.** Pure scalar re-emission with an invariant ray, or a covariant local rule with only scalar conditioning data, gives fresh directions (§32). The weaker property of volume balance suffices for nondecreasing positional entropy even with dependencies (§33). Neither exponential waiting nor a central limit theorem is required for this sign. The choice of a physical record to discard and the information composition rule still matter.

**Dynamics.** The free scalar mass-shell equation follows on the phase orbit without selecting a differential order (§34). Additional branches and nonminimal couplings are not ruled out by that orbit. In a completed field theory, commutator preservation alone still does not fix an infinite-mode representation (§25).

## A direct comparison across the three papers

Prepare an isotropic pulse on an aperture free of caustics. Record integrated count per physical area in calibrated cells. Independently obtain the area of those cells and compare its normalized distribution against the inverse-fluence reconstruction. Use complex phase scans to infer the angular moments. Finally compare the matched amplitude overlap with the predicted entropy distance. Repeat with angularly uniform focusing. The relative signal should then disappear even if the absolute area has changed. A matched optical profile is a distinct coherent preparation, so the test is informative only if its profile and phases are calibrated independently of the observed fringe.

This is the extent of the physical unification proved here. A physical count, an optical amplitude and a geometrical area need no longer be fitted as three arbitrary functions on the same cut. The equality is conditional on the specified propagation and sampling. The programme's stronger goal of deriving the complete measurement event, material action and thermodynamic state from the crest alone remains open.

# Sources and reproducibility

The original manuscripts use long chapter and theorem designations. Line numbers in this study refer to the Markdown blobs below. The preceding analysis uses targeted passages and independent derivations. It is not a line-by-line certification of those manuscripts. The preceding companion *The McGucken Sphere Operator*, v8, 20 December 2026, supplied the starting calculations on spherical means, directional translation and the distinction between absorption and tracing.

**[Q]** E. McGucken, *Quantum Mechanics Derived from the McGucken Principle, 19 December 2026*. Git blob adab7863f35ca8189bcba95eaee689c24a81241e.

<https://github.com/ElliotMcGucken/McGucken-Light-Time-Dimension-Theory-dx4dt-ic/blob/d8efcd3b088b7600d948d1267333c90a7be29c53/2026-12-19_Quantum_Mechanics_Derived_from_the_McGucken_Principle_A_Complete_Derivation_as_a_Chain_of_Theorems_with_Appendix_A_v9.md>

**[G]** E. McGucken, *General Relativity Derived from the McGucken Principle, 16 December 2026*. Git blob 3343bbe39315c0bbec3b73ddc018bc49677a13f7.

<https://github.com/ElliotMcGucken/McGucken-Light-Time-Dimension-Theory-dx4dt-ic/blob/d8efcd3b088b7600d948d1267333c90a7be29c53/2026-12-16_General_Relativity_Derived_from_the_McGucken_Principle_dx4dt-ic_the_Geometric_and_Algebraic_Channels_of_McGucken_Duality.md>

**[T]** E. McGucken, *Thermodynamics Derived from the McGucken Principle, v176, 16 December 2026*. Git blob ea0a322d680588b26e65ea68f9200e9b6a5cc300.

<https://github.com/ElliotMcGucken/McGucken-Light-Time-Dimension-Theory-dx4dt-ic/blob/d8efcd3b088b7600d948d1267333c90a7be29c53/2026-12-16_Thermodynamics_Derived_from_the_McGucken_Principle_Chain_of_Theorems_of_dx4_dt_eq_ic_v176.md>

**[S]** M. H. Stone, “On One-Parameter Unitary Groups in Hilbert Space,” *Annals of Mathematics* 33 (1932), 643–648. <https://doi.org/10.2307/1968538>

**[J]** T. Jacobson, “Thermodynamics of Spacetime: The Einstein Equation of State,” *Physical Review Letters* 75 (1995), 1260–1263. <https://arxiv.org/abs/gr-qc/9504004>

**[L]** D. Lovelock, “The Einstein Tensor and Its Generalizations,” *Journal of Mathematical Physics* 12 (1971), 498–501. <https://doi.org/10.1063/1.1665613>

**[H]** R. Horodecki, P. Horodecki and M. Horodecki, “Violating Bell inequality by mixed spin-1/2 states: necessary and sufficient condition,” *Physics Letters A* 200 (1995), 340–344. <https://www.osti.gov/etdeweb/biblio/76789>

**Reproduction.** Use wave numbers in radians per length, natural logarithms, normalized solid angle and $x^0=ct$. The accompanying audit gives the checks on quadrature, phase, curvature and normalization. Source symbols $T_{ab}$ and $R_{ab}$ stand for total stress and Ricci. Scalar $R$ denotes a front radius except in the contracted curvature identity in Section 11, where it is the curvature scalar.
 
**[Sh]** D. Shale, “Linear Symmetries of Free Boson Fields,” *Transactions of the American Mathematical Society* 103 (1962), 149–167. <https://doi.org/10.2307/1993745>
