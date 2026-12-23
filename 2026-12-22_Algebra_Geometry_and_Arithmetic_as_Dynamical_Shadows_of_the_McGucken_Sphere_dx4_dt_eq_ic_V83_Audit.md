# Algebra, Geometry and Arithmetic as Dynamical Shadows of the McGucken Sphere
## V83 · Separate source and derivation audit · 22 December 2026

**The McGucken Principle.** $dx_4/dt=ic$. The fourth dimension is expanding at the velocity of light $c$ as a spherically symmetric wavefront carrying the action $h$, with its volume defining relativity's null sphere and quantum nonlocality. From every event the expansion proceeds. Its wavelength sets the action scale, and every point reached can become a new McGucken Point.

**Assignment.** “Yes add all this to V83. Reaudit the remaining 30 observations and derive all remaining assumptions from the FULL McGucken Principle and earlier theorems along BOTH independent channels. SymPy first. Cut nothing. TeX, PDF and separate audit.”

### Verdict on the preceding audit

The previous standalone ledger underrepresented the inherited McGucken laws. The book itself already carried the physical interpretation, and §998 already qualified the ambiguous L32 headline. Credit for those results belongs to the earlier work. The preceding ledger revision restored twelve entries. Its scope paragraph is historical in §1022. This edition addresses the other thirty substantively and retains the earlier version of every cell. The old phrase “source locations checked only” describes the previous audit.

I found no basis for a wholesale replacement charge in the passages examined. I found a more precise attribution problem. A measurement rule written as a projection, rotation or transfer matrix can obscure how the physical front supplies the directions, phase, action and opportunity for a record. Conversely an operator identity can do real work that the word “Sphere” alone cannot do. Both dependencies must be visible. The source's instruction on inherited work at V82 line 10987 and the calibrated-reading distinction at 14034–45 are applied together.

The experiments motivate the physical principle and constrain its predictions. Examples include light propagation, frequency transfer, interference, recoil and entangled correlations. V82 §§930–932 distinguish actual evidence, apparatus models and proposed tests. The Table L wording and source identifiers are reproduced in each new pair. Some entries describe possible laboratory protocols. No claim is made that forty-two independent experiments determined the complete principle uniquely. No fresh raw-data analysis was performed. In particular, the E7 and C12 comparisons in §§1000–1002 are inherited. The C12 residual survives elimination of the common gain.

### What was derived and what was not

* **Proved within the stated mathematical domains.** Examples include the exact sampling ambiguity in L05, three-phase recovery in L08, the compression criterion in L13, graph reconstruction in L18 and L29, a twofold ambiguity in L41, and recovery of two response constants in L39. These conclusions have explicit constructions or nonidentifiability witnesses.
* **Conditional physical derivations.** The new paired arguments identify every common premise used locally. Recovering a nuisance parameter from additional measurements removes the need to assume its numerical value. This is different from deducing that a laboratory must have that value. The earlier residual input is preserved in the ledger for comparison.
* **Assumptions defining an experiment.** Keeping the full physical law unchanged, one can vary an aperture, rotate a dipole, choose a different source sequence, or use a different clock offset. For example, two admissible slits of distinct widths larger than a wavelength yield different first zeros under the same propagation law. Neither channel can logically force a unique freely selected width. This is a counterexample to a universal demand for settings, with no conclusion about whether the field equations follow.
* **Unresolved proofs.** I did not establish two globally disjoint foundational derivations for the thirty items. Section 1005 is one information theorem in two forms. L16, L20 and L30 give distinct sufficient starts with different physical restrictions. L08, L12, L22 and L38 share central response structures. The locality requirements for an exchange proof, universal material response, and selection of the exterior field law from the principle alone are not newly proved here. No failure of a local argument has been promoted into a no-go theorem for the entire programme.

### A source correction affecting L38 and L39

[McGucken QM v9, frozen 21 December source](https://github.com/ElliotMcGucken/McGucken-Light-Time-Dimension-Theory-dx4dt-ic/blob/fc4f44f8049616947bc9818658abd249dc56427e/2026-12-21_Quantum_Mechanics_Derived_from_the_McGucken_Principle_A_Complete_Derivation_as_a_Chain_of_Theorems_with_Appendix_A_v9.md). W.3 Step 4, lines 57374–57400, credits the Sphere's rotation and distinguishes representation classification from the spin-statistics step. The positive-energy citation there is compressed. W.2 at 57097 concerns covariance. W.6 at 57682 states spectral support. W.3 Step 2 at 57347–65 explicitly uses W.6. W.5 at 57566 supplies the free-expansion vacuum construction. Its zero sector contains the invariant vacuum vector under second quantization. Uniqueness requires control of invariant vectors in the other sectors. The earlier scalar commutator calculation starts with a bosonic expansion. It verifies a locality property there. It cannot be reused as an independent derivation of photon exchange. V83 §1021 restores the intended linkage and gives a two-mode test of why a rotation alone does not decide the permutation sign.

### Scope and reproducibility

I used the V82 TeX, the corrected 42-row ledger including the later geometry and algebra columns, the earlier reduction and question locations, the previous correction, the focused passages cited above, and the selected QM passages in the evidence folder. For the thirty rows I read the paired arguments as recorded in the ledger and checked their locations against the source. I did not reread every line of the book, re-audit every transitive dependency of the external GR and QM chains, or independently reproduce every experiment. A locator check is not counted as a proof. Prior work and V83 deductions are separated below. Reported V82 line numbers before the insertion remain valid in V83.

The manuscript retains V82. The new part is inserted before the closing discussion. Only the cover version and PDF metadata version are changed outside the insertion. Removing that part and restoring the two version markers recovers V82 exactly. New headings are in the PDF bookmarks. The original guide remains as edition history. Use the complete package to compile with its eight accompanying PDF assets. Run pdflatex until references stabilize. The inherited amsmath delimiter warning remains.

The initial contrast and V82 checks were rerun before the new calculations. The thirty SymPy entries check selected identities. Additional matrix and calculus tests were run separately. One early L39 simplification stalled on complex square roots. Expanding the product before simplification verified the same expression. These are algebraic checks only. The scripts do not test the truth of physical premises, originality, or proof independence.

### Verification log

~~~text
verify83.py
V82 recovered. SHA-256 1f73fdd4ee103bb86546ef5217ad5aabedece92db439d4346a288cc198e91618
Exact complete statement in every one of 58 parts
PDF 2328 pages, text presence and unresolved ?? check passed
18 section destinations checked
All original ledger fields and four TeX locations per row. Thirty later paired arguments present in source and corresponding headings in PDF.
PDF SHA-256 8e0156bbeb31b22e2ceb93b9b29ed0494390c6a118813721ef29aa6313437a1b

sym83.py
L04 PASS
L05 PASS
L06 PASS
L07 PASS
L08 PASS
L09 PASS
L11 PASS
L12 PASS
L13 PASS
L14 PASS
L15 PASS
L16 PASS
L18 PASS
L20 PASS
L21 PASS
L22 PASS
L23 PASS
L25 PASS
L26 PASS
L27 PASS
L28 PASS
L29 PASS
L30 PASS
L31 PASS
L36 PASS
L37 PASS
L38 PASS
L39 PASS
L40 PASS
L41 PASS
1.14.0

extra83.py
verified trine dyads
verified zero trine bias
verified lossless basis rank
verified compression defect
verified independent weighted modes
verified spectral fit
verified recoil identity
verified orbital variance
verified Doppler elimination
verified splitter inversion
verified cavity characteristic
verified purity via trace
verified chart connection
verified curvature
verified record visibility Jacobian
verified two settings singular at zero
verified phase plane divergence
verified slit first null

contrast.py
1/2 1 sqrt(5)
1/2 1/2 sqrt(2)
{1/4: 2, 0: 1, 1/2: 1}
PASS 1.14.0

sym82.py
1.14.0
clock C8 PASS
smaller radius PASS
derivative PASS
modular ratio PASS
independent gain ambiguity PASS
decay response PASS
rise response PASS
decay stationary PASS
stationary exponent PASS
decay maximum PASS
equal limit PASS
equal pulse PASS
time ns 36.62856877
rising % 2.948035251
decaying % 1.655634763
matched increase % 84.72640247
duration corrected increase % 78.06072426
observed increase % from rounded peaks 55.61797753
fractional shift per mm -1.091509705e-19
first reported residual in quoted uncertainty units 0.4782608696
second reported residual in quoted uncertainty units -0.7037037037
dipole hemisphere PASS
quadrupole hemisphere PASS
cap anisotropy PASS
cap factor PASS
five trace-free axes PASS


~~~

### Thirty paired reviews

The original priced task can differ from the V83 reconstruction. In particular, extra settings used to reject a model do not silently alter the earlier minima. A signed mean, a setting, a registered event, a repeated trial and an emitted Sphere have different costs. P, B and D retain the definitions of the earlier resource ledger.

#### L04. Invariant expansion · §1006 · p. 2274

**Observation.** Rotate optical resonators and compare frequencies. This tests directional variation of round-trip propagation [O1].

**Source.** V82 lines 7073 and 7688. Paired discussions start at 7942 and 41280. §§930–931, O1.

**Inherited result.** The cross-rotation ratio cancels stable gains. The measured optical constraint goes beyond one contrast. **Earlier residual.** Cavity geometry, material response and clock calibration.

**Geometric route.** At each McGucken Point compare the two opposite generators. For a candidate quadratic interval, subtract the two null conditions to kill its mixed time-space term. Addition fixes its spatial restriction on the whole unit sphere. Rest calibration sets its scale. A fixed mirror pair a distance $L$ apart therefore closes a vacuum trip in $2L/c$ in every orientation.

**Algebraic route.** Theorem C instead reconstructs $T^2-|X|^2$ from the mean and variance of the complete spherical readout as $M^2-3V$. For two stable instrument gains $a,b$ with directional responses $x,y>0$, take ratios before and after interchange. Their quotient is $(ax/by)/(ay/bx)=(x/y)^2$. The positive root eliminates both gains.

**Derived scope.** The conformal class follows in the quadratic sector. The interchange removes an absolute calibration. Orientation-dependent strain can absorb any change of $x/y$ into the gains. O1 tests specific round trips.

**Dependency ruling.** Common scales and stable gains. The cone follows in the quadratic class. Gain cancellation is an instrument result. An orientation-dependent gain could fake anisotropy.

**Previously priced task.** One round-trip anisotropy contrast with a rotated, sequentially probed passive cavity. P, B, D = 2, 0, 2.

#### L05. Continuous advance · §1006 · p. 2274

**Observation.** Scan an interferometer arm and record fringe phase against displacement over the instrument's resolution.

**Source.** V82 lines 7074 and 7690. Paired discussions start at 7954 and 41288. XVI.25 and §925.

**Inherited result.** A continuous marked phase supplies an unwrapped ruler when the variation bound fixes the branch. **Earlier residual.** Coherence, arm geometry and path index.

**Geometric route.** The returning Sphere accumulates two extra traversals of a displacement $d$ at normal incidence. In a vacuum one full action turn then spans $d=\lambda/2$. Given a continuous nonvanishing mark and a starting lift, extend around overlapping short arcs. Agreement on overlaps propagates a unique turn count.

**Algebraic route.** With $k=2\pi/\lambda$, the readout $e^{2ikd}$ has kernel $(\lambda/2)\mathbb Z$ in displacement. For successive changes strictly smaller than $\lambda/4$ in magnitude only one representative is admissible. At equality the two endpoints give the same phase.

**Derived scope.** This derives a sharp sampling condition for the single-frequency protocol. A disappearing mark permits a missed turn. Neither the material index nor a mechanical speed bound comes from the radial speed of the Sphere.

**Dependency ruling.** Coherent phase and path calibration. The interval for unique sampling is derived. Continuity alone does not bound successive phase jumps.

**Previously priced task.** First test of constant phase slope in an equally spaced sequential scan. P, B, D = 3, 0, 3.

#### L06. Repeated advance · §1007 · p. 2275

**Observation.** Count successive pulses from a mode-locked laser and compare the repetition rate [O2].

**Source.** V82 lines 7075 and 7692. Paired discussions start at 7962 and 41294. C2 and §966.

**Inherited result.** Fixed propagation preserves intervals. The single-clock crossing theorem counts distinct direct crests. **Earlier residual.** Preparation periodicity is not implied by every-event capacity.

**Geometric route.** The same receiver at fixed range meets fronts from a fixed source at $t_j+R/c$. Subtract successive arrivals to remove the entire range. Conversely a future timelike receiver cannot count a direct front from one apex twice, since its distance from the apex grows more slowly than the front.

**Algebraic route.** For retarded translation $D_s f(t)=f(t-s)$, $D_sD_T=D_TD_s$. With a time-independent path and a preserved mode, a period at launch is a period at reception. For a pure delay the inverse translation proves the converse on the whole history.

**Derived scope.** The measured spacings test periodicity without a range calibration. A single pulse and a periodic train both obey the same renewal permission. McHuygens capacity supplies possible origins. The physical source selects the train.

**Dependency ruling.** A stationary delay rather than a new emission law. The source period can be read at reception. Repetition is tested by the isolated-pulse alternative.

**Previously priced task.** Compare two successive periods on a single receiver. P, B, D = 3, 0, 3.

#### L07. Completed cycles · §1007 · p. 2275

**Observation.** Count fringe crossings or use a calibrated frequency comb. A pulse can contain many carrier cycles [O2].

**Source.** V82 lines 7076 and 7700. Paired discussions start at 7974 and 41302. C2 and XVI.25.

**Inherited result.** Completed returns count action in units of h given the marked-cycle rule. **Earlier residual.** Phase continuity, timing reference and mode locking.

**Geometric route.** On a continuously marked McGucken Sphere each full turn carries $h$. Cut a loop into arcs shorter than half a turn, lift them successively and telescope. Closure forces the sum to be $2\pi n$, hence action $nh$ for the lifted mark. The integer survives every deformation preserving the mark.

**Algebraic route.** If the complex field returns with slip $\delta$ after $T$, multiplying by $e^{-i\delta t/T}$ gives a periodic function. The allowed angular frequencies are $(2\pi j+\delta)/T$. Subtracting adjacent allowed labels removes the unknown slip exactly.

**Derived scope.** The lattice follows from the return law. Missing teeth can make observed spacings integer multiples of $2\pi/T$. No absolute clock phase is needed for this difference. Mode locking is a source property.

**Dependency ruling.** Return with constant slip. Action winding and frequency spacing answer different questions. A missing harmonic leaves the grid underdetermined.

**Previously priced task.** Bracket one marked cycle by consecutive crossings with a trusted continuity monitor. P, B, D = 2, 0, 2.

#### L08. Phase · §1008 · p. 2276

**Observation.** Recombine delayed paths or reconstruct a photon's transverse phase relative to a reference [O3].

**Source.** V82 lines 7077 and 7702. Paired discussions start at 7982 and 41308. XVII.7–8 and §924.

**Inherited result.** Interference with a reference restores relative phase lost by the scalar record. **Earlier residual.** Relative phases and coherent mixing.

**Geometric route.** Carry a reference of known nonzero magnitude $b$ through three equally spaced action phases on the same wavefront. In the phase plane their unit vectors $n_j$ sum to zero. For a common offset the intensities have form $I_j=A+2b\,n_j\cdot z$. The weighted vector sum gives $3bz$ since the three dyads sum to $3I/2$.

**Algebraic route.** Take $\theta_j=2\pi j/3$. Roots of unity cancel the constant and conjugate terms, giving $z=\sum_j I_j e^{i\theta_j}/(3b)$ in complex notation. With two scalar readings the linear system for the offset and two quadratures has a kernel that changes $z$.

**Derived scope.** Three readings suffice and are necessary for this menu with an independent unknown additive background. XVII.7--8 supplies the interference law. Drifting offsets or a lost reference defeat the cancellation. These are shared premises.

**Dependency ruling.** Calibrated reference and quadratic intensity. Three-step inversion with an unknown background. The two proofs are real and complex forms of one measurement.

**Previously priced task.** Unknown relative phase from simultaneous calibrated quadratures with an independent oscillator pulse. P, B, D = 1, 1, 2.

#### L09. Perpendicularity · §1008 · p. 2276

**Observation.** A quarter-wave plate imposes a relative phase on orthogonal polarization axes. This supplies a controllable quarter-turn.

**Source.** V82 lines 7078 and 7704. Paired discussions start at 7994 and 41316. §§919–920 and X6.A.

**Inherited result.** A quarter turn probes the correspondence between physical orientation and the receiver plane. **Earlier residual.** A physical retardation of one quarter cycle requires a material or geometric path.

**Geometric route.** Use the perpendicularity of the oriented McGucken mark. In the plane selected by a propagation direction and a transverse reference, positive displacement through one quarter wavelength turns the phase radius to its positive normal. Two matched vacuum arms realize that displacement without specifying a crystal.

**Algebraic route.** On the oriented mark $J^2=-I$. Separate even and odd powers to get $e^{uJ}=I\cos u+J\sin u$. The wavelength clause gives $u=2\pi\Delta\ell/\lambda$. At $u=\pi/2$ this is $J$. Squaring the result gives the opposite radius and four steps close.

**Derived scope.** The sign convention follows the chosen positive phase transport of X6.A. The phase of a delayed field written with the opposite exponential convention reverses. A quarter turn is $\pi/2$. The special value $\pi/4$ is half that angle. A retarder's thickness requires its dispersion.

**Dependency ruling.** An oriented phase mark and a path standard. The vacuum construction removes a particular plate as a requirement. The algebra represents the same rotation.

**Previously priced task.** Which of two promised opposite quarter turns acted on a known equal-axis input? P, B, D = 1, 0, 1.

#### L11. Conservation · §1009 · p. 2277

**Observation.** Compare both outputs of a low-loss beam splitter with a calibrated input, accounting for losses and missed detections.

**Source.** V82 lines 7080 and 7708. Paired discussions start at 8014 and 41330. XVI.24 and §933.

**Inherited result.** The complete radial map is onto. Two integrated fluxes test one interval of transport. **Earlier residual.** Norm conservation for all inputs, linearity, completeness. In infinite dimensions surjectivity needs proof.

**Geometric route.** Follow every angular patch between radii $R,S>0$. In the lossless McGucken flux sector its area changes by $(S/R)^2$. Equality of integrals on every patch fixes the squared amplitude factor almost everywhere. The inverse radial correspondence and opposite phase shift return any target profile to the first sphere.

**Algebraic route.** On the full complex screen let $J_R f(n)=R e^{-i\chi_R(n)} f(Rn)$ with area measure on the sphere. Its explicit inverse divides by the nonzero multiplier. Then $U_{S,R}=J_S^{-1}J_R$ is onto, preserves the norm, and composes by cancellation. No dimension count is needed.

**Derived scope.** This removes a separate surjectivity axiom for this transport. One conserved total alone allows redistribution. The amplitude law and linear phase transport specify the sector. In a two-port experiment four incident rays $e_1,e_2,(e_1+e_2)/\sqrt2,(e_1+i e_2)/\sqrt2$ test all entries of $U^\dagger U$ under linearity.

**Dependency ruling.** Lossless patch transport, phase map and linearity. Onto transport follows from the explicit inverse. A finite port test cannot establish completeness of an infinite screen.

**Previously priced task.** Test both output fluxes with incident flux calibrated. P, B, D = 1, 0, 2.

#### L12. Superposition · §1009 · p. 2277

**Observation.** Open two paths to a characterized single-photon source. Compare fringes with the separate path distributions [C16].

**Source.** V82 lines 7092 and 7710. Paired discussions start at 8022 and 41336. §§918A, 932 and E4.

**Inherited result.** Localized hits and an interference law can be read from one class of repeated preparations. **Earlier residual.** Exact linear response or quadratic action, indistinguishability, boundary data.

**Geometric route.** For indistinguishable histories use the coherent addition rule of the marked Sphere. The diagonal of the phase parallelogram has squared length $a^2+b^2+2ab\cos\phi$. The other diagonal is produced by a half-turn. Their sum of squares must equal twice the sum from separate arms.

**Algebraic route.** With records $d_0,d_1$ of unit norm, expand the squared norm of $a d_0+be^{i\phi}d_1$. The cross term changes sign at $\phi+\pi$ even for partially distinguishable histories. Thus the same sum rule survives every fixed overlap.

**Derived scope.** A fourth intensity tests the first three for stable arm weights and common background subtraction. It cannot prove linearity in every medium. A quartic field invariant contributes a cubic variation while preserving phase symmetry, as anticipated in the linear constitutive discussion.

**Dependency ruling.** Coherent addition and fixed arm weights. A sum rule survives partial tagging. Both forms use the same quadratic response. A nonlinearity can invalidate it.

**Previously priced task.** One sample in each of the two separate-path controls and the joint exposure. P, B, D = 3, 0, 3.

#### L13. Distinguishable directions · §1010 · p. 2278

**Observation.** Label ports of a photon router. Count distinct outcomes and sequences in a discrete optical walk [O4].

**Source.** V82 lines 7093 and 7718. Paired discussions start at 8034 and 41344. R6 and XVII.1.

**Inherited result.** A spatial choice becomes a label through a calibrated router. An entire walk has a larger record. **Earlier residual.** Port decomposition, mixing matrix and record policy.

**Geometric route.** Partition a McGucken screen into disjoint patches up to null boundaries. A field confined to one patch stays there under repeated ideal selection. If only a restricted class of profiles is accessible, a cut edge need not belong to that class. Even a uniform mode is taken outside its span by a partial aperture.

**Algebraic route.** Let $P$ select a patch and $Q$ the accessible subspace. For $E=QPQ$ on that subspace, $E-E^2=QP(I-Q)PQ$. The right side is a squared norm form, zero exactly when $P$ preserves the accessible subspace. The uniform mode gives $E=pI$ for area fraction $p$.

**Derived scope.** The sharpness condition is derived. It does not require a particular sorter. In a one-mode compression $0<p<1$ gives nonzero defect $p(1-p)$. An actual routing matrix remains controllable.

**Dependency ruling.** A complete patch space and a declared accessible subspace. Compression is sharp precisely for invariant subspaces. This is stronger than merely noting possible failure.

**Previously priced task.** Read the output of a promised lossless two-direction router. P, B, D = 1, 0, 1.

#### L14. Angular distribution · §1010 · p. 2278

**Observation.** Repeat spontaneous emission from oriented emitters. Bin directions by calibrated solid angle and detector efficiency.

**Source.** V82 lines 7094 and 7720. Paired discussions start at 8042 and 41350. §918A and §1004.

**Inherited result.** Eight calibrated scalar cap probabilities identify a normalized real angular density through degree two at fixed age. **Earlier residual.** Preparation symmetry, source type and angular response.

**Geometric route.** Antipodal pairs contribute one point to every hemisphere apart from the boundary. Any normalized even angular density therefore gives one half to every hemisphere. The isotropy of the advancing Sphere permits an oriented source on it. Rotating the source uniformly relative to a fixed detector restores uniformity by transitivity.

**Algebraic route.** For $p(n)=[1+\epsilon P_2(n\cdot a)]/(4\pi)$ and $|\epsilon|<1$, a cap $n\cdot a\ge1/2$ has probability $1/4+3\epsilon/32$ by direct integration. Thus $\epsilon$ follows from one exact cap probability in this known-axis family, without assuming isotropic emission.

**Derived scope.** The null space is physical information about the measurement. Section 1004 treats the eight-parameter case. One cap probability takes repeated trials. A co-rotating response changes the experiment.

**Dependency ruling.** Uniform angular measure for the average, fixed acceptance. Antipodal pairing gives a general null space. A cap identifies a coefficient in a specified family only.

**Previously priced task.** One angular-bin trial for an oriented emitter. P, B, D = 1, 0, 1.

#### L15. Surface expansion · §1011 · p. 2279

**Observation.** Compare flux through equal areas at two radii for an isotropic source. Integrate over the full sphere separately.

**Source.** V82 lines 7095 and 7722. Paired discussions start at 8054 and 41358. C8, §924, §933 and §999.

**Inherited result.** The calibrated difference and ratio inverse appears in several distinct McGucken constructions. **Earlier residual.** Transparent outgoing propagation and specified screen geometry.

**Geometric route.** Track a common solid angle along the freely expanding McGucken Sphere. Its area scales as $R^2$, so a fixed carried flux gives inverse square density. For the same emission history and a known radial baseline $d>0$, $\sqrt{F_1/F_2}=(R+d)/R$ gives $R=d/(\sqrt{F_1/F_2}-1)$.

**Algebraic route.** For an unknown common positive strength $K$, $F^{-1/2}=R/\sqrt K$. Two values determine its slope and intercept against the baseline. A third equally spaced reading must obey $F_3^{-1/2}-2F_2^{-1/2}+F_1^{-1/2}=0$. This is the intensity version of C8.

**Derived scope.** Absolute gain cancels. The inferred age is $R/c$ for direct propagation. Unknown independent gains can fit arbitrary positive readings at any proposed radius. One must compare the same retarded mark and correct projected areas.

**Dependency ruling.** Same ray, retarded mark and throughput. A baseline removes absolute strength. The inverse and the third-site check are consequences of one flux law.

**Previously priced task.** Compare local surface flux at two radii. P, B, D = 1, 0, 2.

#### L16. Propagation · §1011 · p. 2279

**Observation.** Change aperture width and screen distance. Compare the measured diffraction pattern with wave propagation.

**Source.** V82 lines 7096 and 7724. Paired discussions start at 8062 and 41364. §§918–918A.

**Inherited result.** A finite field and a normalized distribution have different dimension counts. **Earlier residual.** Distribution type, field content, aperture and boundary conditions.

**Geometric route.** On the punctured future cone in a flat calibrated region, rotations align the generators and a longitudinal boost changes their scale. A scalar invariant density relative to invariant cone measure is therefore constant. For $T=ct>0$, resolving $\delta(T^2-r^2)$ at the positive root gives $\delta(T-r)/(2r)$.

**Algebraic route.** The radial scalar equation for $\psi$ becomes $(\partial_T-\partial_r)(\partial_T+\partial_r)(r\psi)=0$. Excluding the incoming branch gives $r\psi=f(T-r)$. Thus the translated profile at a second radius is obtained by multiplying by the inverse radius ratio.

**Derived scope.** Sections 918--918A supply the respective invariant-measure and field settings. An incoming solution also solves the equation. The two routes agree on outgoing profiles within their common domain. For a uniform slit of width $a$ in the scalar far field, the edge phase difference is $2\pi a\sin\theta/\lambda$. Equal phasors distributed over one full turn cancel. Equivalently $\int_{-a/2}^{a/2}e^{ikx\sin\theta}dx=a\,\mathrm{sinc}(ka\sin\theta/2)$ with $\mathrm{sinc}(u)=\sin(u)/u$. The first zero selects $a\sin\theta=\lambda$ when accessible. A particular aperture and its illumination do not follow from the cone.

**Dependency ruling.** Invariant cone density or outgoing radial scalar equation. Distinct conditional starts give the same exterior profile. They do not independently select the field content.

**Previously priced task.** Two positions of a diffraction profile at two sequential aperture widths. P, B, D = 2, 0, 4.

#### L18. Frequency · §1012 · p. 2280

**Observation.** Measure emission lines, beat frequencies or the slope of photoelectric stopping voltage against frequency [C7, O2].

**Source.** V82 lines 7098 and 7728. Paired discussions start at 8082 and 41378. C2, C4 and §930.

**Inherited result.** A periodic mark yields a calibrated frequency. A second clock permits beating. **Earlier residual.** Atomic Hamiltonian and emitter state for particular spectral lines.

**Geometric route.** Each completed wavelength of the advancing Sphere marks one action cycle. With preserved coherence, count signed relative turns of three marks over the same clock interval. The advance of the first relative to the second plus that of the second relative to the third equals the first relative to the third. This cancels even a common drifting phase.

**Algebraic route.** For stationary amplitudes with time factors $e^{-iE_j t/\hbar}$, define oriented beat frequencies $\nu_{ij}=(E_i-E_j)/h$. The incidence equations on a connected comparison graph determine all energies up to one constant. Indeed two solutions differ equally at the ends of each edge, hence everywhere. Every loop sum vanishes.

**Derived scope.** A spanning tree suffices for signed differences and each additional edge tests closure. Unsigned beats lose order. The action scale fixes conversion. A chosen atom and its binding Hamiltonian select actual lines.

**Dependency ruling.** Signed coherent comparisons. A tree fixes energy differences and a held-out edge tests them. Matter line formation remains outside that inversion.

**Previously priced task.** Select one of two promised spectral bins. P, B, D = 1, 0, 1.

#### L20. Interacting histories · §1012 · p. 2280

**Observation.** Measure thermal bunching or two-photon coincidences at a splitter [O6, O7]. Interference can occur without direct photon interaction.

**Source.** V82 lines 7100 and 7738. Paired discussions start at 8102 and 41392. V52 §11 and §993.

**Inherited result.** Joint probabilities can reveal effective losses from a common emission under specified conditions. **Earlier residual.** Single thermal mode and factorial counting response.

**Geometric route.** In the circular Gaussian sector of the phasor plane, annular area $2\pi r\,dr$ with density $e^{-r^2/m}/(\pi m)$ makes intensity $r^2$ exponential. Its variance is $m^2$. Independent intensities therefore give excess normalized second moment $\sum m_j^2/(\sum m_j)^2$.

**Algebraic route.** With stationary McGucken exchange links of V52 section 11 and zero boundary current, $P_{n+1}=qP_n$, $0<q<1$. The normalized generating function $(1-q)/(1-qs)$ gives factorial moment $2m^2$ at $s=1$. Expanding the total factorial moment over independent modes adds the cross terms $2m_i m_j$ for $i<j$.

**Derived scope.** Both give $M_{\rm eff}=1/(g^{(2)}-1)$ under the respective counting laws. Cauchy's inequality gives $M_{\rm eff}\le M$ with equality for equal positive means. A noninteger estimate is possible. Mode independence and factorial detection require evidence.

**Dependency ruling.** Independent modes with specified intensity or occupation statistics. Distinct conditional routes. Unequal mode weights identify an effective count, generally below the actual count.

**Previously priced task.** One two-gate coincidence trial for a common-source pair. P, B, D = 1, 0, 2.

#### L21. Irreducible scale comparisons · §1013 · p. 2281

**Observation.** Compare integer-delay paths with a calibrated ruler. Exact divisor tests on the labels certify primality [E17].

**Source.** V82 lines 7101 and 7740. Paired discussions start at 8114 and 41400. XVI.25 and §931.

**Inherited result.** The phase ruler implements divisibility for certified integer labels. **Earlier residual.** Faithful labels and precision. No optical law of prime occurrence.

**Geometric route.** A marked McGucken ruler attaches $h$ to a completed wavelength. For a promised integral length in these units, open error intervals of radius $1/2$ around distinct integers are disjoint. A midpoint gives two solutions when the boundary is admitted. The label needs an unwrapped count.

**Algebraic route.** An independent residue test uses the characters $e^{2\pi i n/d}$. Consecutive residues on the unit circle are separated by $2\sin(\pi/d)$ for $d\ge2$. Complex readout error strictly less than half this chord permits unique nearest-residue decoding. The identity residue tests divisibility.

**Derived scope.** The two error bounds refer to different observables. A phase modulo one turn alone identifies no winding number. With faithful labels a composite integer has a nontrivial divisor no larger than its square root by pairing factors. The source need not favor prime labels.

**Dependency ruling.** A promised grid and bounded readout error. Length and residue bounds use different data. Optical resolution does not imply an integer promise.

**Previously priced task.** Compare two serial delay marks against a calibrated length unit. P, B, D = 2, 0, 2.

#### L22. Relationships among observations · §1013 · p. 2281

**Observation.** Vary polarization analysers and reconstruct a density matrix from repeated joint settings [O8].

**Source.** V82 lines 7102 and 7742. Paired discussions start at 8122 and 41406. §931 and XVII.8.

**Inherited result.** The manuscript supplies both single-qubit and joint Pauli measurement menus. **Earlier residual.** A known two-mode sector, reference axes and calibrated outcomes.

**Geometric route.** On a fixed generator the normal plane of the McGucken Sphere has two real transverse directions. With a coherent complex vector mark this gives two complex components. After unresolved labels are traced out, three calibrated planes $n_j\cdot r=m_j$ meet at a unique point precisely when their normals span space, for unrestricted interior states.

**Algebraic route.** Take $\rho=(I+r\cdot\sigma)/2$. With $N$ the matrix of row axes, $r=N^{-1}m$. If $N$ has a nonzero null vector $v$, sufficiently small opposite multiples of $v$ are two valid states with identical means. A fourth direction $a$ predicts $a^TN^{-1}m$.

**Derived scope.** The condition is sharp for this binary menu. A simultaneous rotation of state and apparatus is invisible. Transversality selects the sector only for a transverse vector field. It does not calibrate the laboratory axes.

**Dependency ruling.** A transverse two-mode reduction and calibrated axes. Geometric planes and linear inversion share a measurement map. The null-vector construction proves necessity for interior states.

**Previously priced task.** Single-qubit polarization tomography restricted to sequential binary projective settings. P, B, D = 3, 0, 3.

#### L23. Quantized action · §1014 · p. 2282

**Observation.** Compare photoelectric thresholds and transition frequencies. The energy per quantum is fixed by the measured relation $E=h\nu$.

**Source.** V82 lines 7114 and 7744. Paired discussions start at 8134 and 41414. C2, XVI.25 and §930.

**Inherited result.** Action per turn supplies the conversion coefficient under the mechanical phase identification. **Earlier residual.** Mechanical translation pairing, single-quantum exchange and work function.

**Geometric route.** Uniform winding of one action $h$ over one period $T$ gives $h/T$ as the action rate. In the mechanical translation reading of C2 this is energy. Equal frequency increments then span equal energy increments for a single complete exchange, irrespective of a fixed extraction cost.

**Algebraic route.** For thresholds $K_j=h\nu_j-W$ the two columns $(\nu_j,-1)$ are independent at distinct frequencies. Thus $h=(K_2-K_1)/(\nu_2-\nu_1)$ and $W=h\nu_1-K_1$. A third point tests $\sum_{\rm cyclic}K_1(\nu_2-\nu_3)=0$.

**Derived scope.** The intercept is eliminated as an input. The slope measures the action scale only with independent energy calibration and known exchange multiplicity. An unknown constant multiplicity $m$ changes the fitted slope to $mh$. The wavelength clause already contains $h$.

**Dependency ruling.** Mechanical pairing and one complete transfer. A common extraction cost is identifiable. Unknown multiplicity is confounded with the slope.

**Previously priced task.** Fit a photoelectric energy slope with an unknown offset from two frequency settings. P, B, D = 2, 0, 2.

#### L25. Momentum · §1014 · p. 2282

**Observation.** Measure recoil in Compton scattering or force on a reflecting mirror [O9].

**Source.** V82 lines 7116 and 7754. Paired discussions start at 8154 and 41428. V52 §13 and §930.

**Inherited result.** Momentum per marked wavelength links directly to a shift prediction after free recoil conservation. **Earlier residual.** Free mass shell, target preparation and mechanical identification of action.

**Geometric route.** A McGucken mark assigns $h/\lambda$ in the translation pairing. The chord between the incident and exiting directed momenta has squared length $(E^2+E'^2-2EE'\cos\theta)/c^2$. Equate this to the squared recoil momentum from final target energy $mc^2+E-E'$ for the same rest mass.

**Algebraic route.** With signature $(+---)$, square $P'=P+K-K'$ and use $K^2=K'^2=0$, $P'^2=P^2$. At rest $mc^2(E-E')=EE'(1-\cos\theta)$. Inverting gives $\lambda'-\lambda=h(1-\cos\theta)/(mc)$.

**Derived scope.** Two nonforward angles on the same target eliminate $h/(mc)$ by taking the ratio of shifts. The common mass shell and conservation are shared. A changed internal rest mass introduces the invariant difference $P'^2-P^2$ and changes the prediction.

**Dependency ruling.** Unchanged mass shell and four-momentum balance. Both calculations use the same kinematics. Shift ratios cancel the target scale while retaining the angular law.

**Previously priced task.** One recoil component with the initial target momentum supplied. P, B, D = 1, 0, 1.

#### L26. Angular momentum · §1015 · p. 2283

**Observation.** Compare optical torque for opposite circular polarizations and known absorbed power.

**Source.** V82 lines 7117 and 7756. Paired discussions start at 8164 and 41434. V52 §8.

**Inherited result.** Circular characters fix signed angular momentum per quantum in the vector model. **Earlier residual.** Vector representation, rotation generator and absorbed fraction.

**Geometric route.** At a fixed direction rotate the transverse frame. The two circular vector marks turn by opposite phases per rotation. Each full signed winding carries action $\pm h$. Per radian this gives $\pm\hbar$. Complete absorption at power $P$ transfers angular momentum at rate $\pm P/\omega$ since the action rate per quantum is $\hbar\omega$.

**Algebraic route.** Differentiate the rotation characters $e^{\mp i\alpha}$. For equal powers and a common absorbed fraction $A$, a background $b$ gives torques $b\pm AP/\omega$. Their half difference gives $AP/\omega$ and the half sum gives $b$. Hence $A$ is inferred if the transfer is absorption only.

**Derived scope.** This eliminates the torque zero. Reflection or conversion of polarization carries an outgoing angular flux that must enter the balance. A scalar mark is invariant under the axial frame rotation, so the transverse vector premise matters.

**Dependency ruling.** Transverse character and a common absorption-only model. Reversal removes the torque zero. An unobserved outgoing flux can mimic a different absorption fraction.

**Previously priced task.** Compare torque for opposite helicities at calibrated absorbed power. P, B, D = 2, 0, 2.

#### L27. Orbital angular momentum · §1015 · p. 2283

**Observation.** Resolve azimuthal modes of a vortex beam or convert spin into orbital angular momentum [O10].

**Source.** V82 lines 7118 and 7758. Paired discussions start at 8176 and 41442. XVI.25 and V52 §8.

**Inherited result.** Integer winding follows from lifting nonzero closed phase. **Earlier residual.** Mode preparation, reference axis and paraxial approximation.

**Geometric route.** Along a loop on a marked front the phase degree is stable until a zero crosses the loop. For $f(\phi)=1+a e^{i\phi}$ with $0<a<1$ the image is a circle excluding the origin. Its degree is zero throughout this interval.

**Algebraic route.** In the paraxial scalar model the characters diagonalize $-i\hbar\partial_\phi$. Orthogonality gives $\langle L_z\rangle=\hbar a^2/(1+a^2)$ for the normalized example and variance $\hbar^2a^2/(1+a^2)^2$. A pure character instead has zero variance and mean $\ell\hbar$.

**Derived scope.** Thus even an exact topological measurement cannot identify the mean from degree alone. Zero variance selects one angular label in this representation. A reference axis and angularly resolved state remain essential.

**Dependency ruling.** Single-valued nonvanishing contour and a specified rotation operator. Winding and angular momentum are distinct observables. A two-character field tests the inference directly.

**Previously priced task.** Distinguish two promised orbital angular momentum indices. P, B, D = 1, 0, 1.

#### L28. Relativistic frequency change · §1016 · p. 2284

**Observation.** Compare approaching and receding spectral lines of moving emitters using the relativistic Doppler law [C9].

**Source.** V82 lines 7119 and 7760. Paired discussions start at 8184 and 41448. C3–4 and U2–U5.

**Inherited result.** A normalized interval and a crest sequence give a ratio of moving clock rates. **Earlier residual.** Lorentz kinematics and source and receiver velocities.

**Geometric route.** A receding receiver crosses successive spherical crests at coordinate separation $T/(1-\beta)$ with $|\beta|<1$. C3--4 gives proper separation by the transverse relay factor $\sqrt{1-\beta^2}$. Reversal of velocity inverts the frequency factor. Matched approaching and receding readings have geometric mean $\nu_0$.

**Algebraic route.** The two null coordinates of Theorem C scale reciprocally for an interval-preserving collinear map. Write the factors $e^{\pm y}$. The readings are $\nu_\pm=\nu_0 e^{\pm y}$, where $\beta=\tanh y$. Elimination gives $\beta=(\nu_+-\nu_-)/(\nu_++\nu_-)$ with approach labeled positive.

**Derived scope.** The two readings remove the rest frequency under a common source and opposite equal speeds. Independent unknown changes of source frequency destroy this inversion. The invariance of the cone alone allows an overall dilation before clock calibration.

**Dependency ruling.** Reciprocal inertial calibration and a stable emitter. Exchange of velocity sign identifies speed and rest frequency. Changing the emitter defeats the pairing.

**Previously priced task.** Compare approach and recession with one moving source in two runs. P, B, D = 2, 0, 2.

#### L29. Gravitational frequency change · §1016 · p. 2284

**Observation.** In a Pound--Rebka type experiment compensate the gravitational shift between emitter and absorber by controlled motion [O11].

**Source.** V82 lines 7120 and 7762. Paired discussions start at 8198 and 41456. C5, §930, E7 and §1000.

**Inherited result.** C5 already derived the clock ratio by two arguments and gave the millimetre scale. The new comparison uses the published signed gradients. **Earlier residual.** Static observers, common metric clock coupling and lapse solution.

**Geometric route.** In C5, successive direct fronts between stationary endpoints have the same travel time. For matched local clocks $d\tau=Ndt$, so $r_{AB}=\nu_B/\nu_A=N_A/N_B$. Carry this construction around a triangle and each endpoint factor cancels.

**Algebraic route.** For stationary generator $\xi$ and affinely transported null tangent $k$, $k^a\nabla_a(k\cdot\xi)=k^ak^b\nabla_{(a}\xi_{b)}=0$. Local normalization divides by $N$. The equations $\log r_{AB}=\log N_A-\log N_B$ determine a potential on a connected graph precisely when every cycle sums to zero. Integrate along a tree and check each remaining edge.

**Derived scope.** Ratios determine lapse up to one factor without an exterior field equation. Prescribing it from matter is a separate task. A common systematic endpoint bias can mimic a potential. The two E7 comparisons in section 1000 share data.

**Dependency ruling.** Static propagation and universal local clock calibration. A cycle test reconstructs relative lapse, up to endpoint biases and scale. A matter solution is unnecessary for this task.

**Previously priced task.** Compare two heights by sequential resonance estimates. P, B, D = 2, 0, 2.

#### L30. Gravitational deflection · §1017 · p. 2285

**Observation.** Compare apparent positions of sources near and far from the solar limb or study gravitational lensing [O12].

**Source.** V82 lines 7121 and 7764. Paired discussions start at 8206 and 41462. V52 §9 and §990.

**Inherited result.** Bending and delay share one weak-field optical profile. The inherited comparison gives both dynamical routes. **Earlier residual.** Exterior vacuum law or mass equality and conserved mass, weak-field path.

**Geometric route.** Use the two areal mass functions of McGucken GR 11.1.3.3--4. Equality everywhere plus one constant mass fixes $B^{-1}=f=1-2GM/(rc^2)$ after matching. In the weak isotropic chart the excess index is $2GM/(c^2r)$ to first order. The integral of the inward gradient along the straight ray gives $4GM/(bc^2)$ at distant endpoints.

**Algebraic route.** In the Ricci-flat route of V52 section 9, $(\log fB)'=0$ and asymptotic calibration give $fB=1$. Then $(rf)'=1$ fixes $f$ up to the same matched constant. The phase of a monochromatic ray is the index integral times $\omega/c$. Taking its transverse derivative in units $\omega/c$ yields the same angle magnitude.

**Derived scope.** These are two conditional closures. Keeping $f$ fixed and changing $B^{-1}$ to $1-2\gamma GM/(rc^2)$ preserves local orthonormal light speed and static clock ratios but changes the spatial response. This tests the sufficiency of clock data alone, not the entire GR chain.

**Dependency ruling.** Linked mass conservation or a Ricci-flat exterior. Different sufficient dynamics in this symmetry class. The example varying radial response tests the clock data alone.

**Previously priced task.** One angular component of a deflection with unknown unlensed position. P, B, D = 2, 0, 2.

#### L31. Gravitational propagation delay · §1017 · p. 2285

**Observation.** Time radar echoes passing near the Sun and compare with an orbital model including Shapiro delay [O11].

**Source.** V82 lines 7122 and 7772. Paired discussions start at 8213 and 41470. V52 §9 and §990.

**Inherited result.** Timing a near-solar return tests a path-dependent excess above the model baseline. **Earlier residual.** Same gravitational closure, endpoints and time reference.

**Geometric route.** For the weak index excess $K/r$ integrate between fixed longitudinal coordinates $-Z,Z$ at impact $b>0$. The extra one-way time is $D(b)=2K\,\mathrm{arsinh}(Z/b)/c$. Two paths read by the same stable receiver cancel any common additive latency by subtraction.

**Algebraic route.** With phase excess $\Phi=\omega D$ in the nondispersive sector, $\partial_\omega\Phi=D$ and $-(c/\omega)\partial_b\Phi=2KZ/(b\sqrt{b^2+Z^2})$. Denote this last angle by $\alpha(b)$. Thus $D(b_1)-D(b_2)=c^{-1}\int_{b_1}^{b_2}\alpha(b)\,db$ within the approximation.

**Derived scope.** One measured angle fixes $K$ for the stated profile. For distant endpoints the delay difference approaches $(2K/c)\log(b_2/b_1)$. The relation eliminates the mass normalization. It retains path geometry and the common time reference. Bent trajectories contribute beyond first order here.

**Dependency ruling.** One static weak nondispersive profile and stable latency. Differencing removes latency. Deflection and phase slope use the same profile. Varying the endpoints adds boundary terms.

**Previously priced task.** One excess round-trip delay with an independently supplied ephemeris and active transponder. P, B, D = 1, 1, 2.

#### L36. Thermal equilibrium · §1018 · p. 2286

**Observation.** Measure cavity spectra at different temperatures and photon bunching within a coherence time [C5, O6].

**Source.** V82 lines 7138 and 7782. Paired discussions start at 8265 and 41504. XI.11 and V52 §11.

**Inherited result.** A thermal boundary condition selects weights. Mode counting supplies a separate density factor. **Earlier residual.** Vector vacuum, reservoir balance, temperature and photon exchange.

**Geometric route.** For a transverse vector field in the large-box limit, two polarizations on the shell of radius $\nu/c$ give $8\pi\nu^2/c^3$ modes per volume per frequency. In the reservoir limit an added McGucken action cycle costs $h\nu$, changing bath entropy by $-h\nu/T$. Reservoir multiplicity gives ratio $q=e^{-h\nu/(k_BT)}$.

**Algebraic route.** XI.11 supplies the thermal weight in its equilibrium class. Zero stationary exchange current and thermal balance give successive occupation ratio $q$. Normalize the series to get $\bar n=q/(1-q)$. Thus the inferred inverse temperature is $k_B\log(1+1/\bar n)/(h\nu)$. A second mode must give the same value.

**Derived scope.** For this test $\bar n$ is the measured spectral energy density divided by $8\pi h\nu^3/c^3$. Without thermal balance a stationary ratio can vary independently by mode. The Sphere supplies the speed and action scales. Thermal preparation supplies the relation between modes.

**Dependency ruling.** Transverse modes, equilibrium, exchange and radiance calibration. Entropy counting and thermal weights both carry thermal premises. A second frequency tests the common temperature.

**Previously priced task.** Sample two thermal configurations using separate two-gate correlation measurements. P, B, D = 2, 0, 4.

#### L37. Time-reversed preparation · §1018 · p. 2286

**Observation.** Send rising and decaying single-photon envelopes to the same trapped atom and compare excitation histories [C12].

**Source.** V82 lines 7139 and 7790. Paired discussions start at 8284 and 41512. L37 p. 503, C12 and §§1001–1002.

**Inherited result.** The inherited peak calculation is extended to the actual reported pulse and lifetime ratio. **Earlier residual.** Measured temporal response, accessible angular modes and reversal conditions.

**Geometric route.** The positive advance supports converging illumination by many prepared directions. Project the time-reversed emission onto the accessible incident modes. The squared projection bounds capture by Cauchy's inequality. For an exponential response cut off at duration $T$, the retained fraction of its squared norm is $1-e^{-\Gamma T}$.

**Algebraic route.** For duration ratio $r=\tau_p/\tau_0$, sections 1001--1002 give $P_+=4\eta r/(1+r)^2$ and $P_-=4\eta r e^{-x_*}$ with $x_*=2r\log r/(r-1)$ and limit 2. Division eliminates $\eta$. Further, $1-P_+/\eta=(1-r)^2/(1+r)^2$, so mismatch has a quadratic penalty near unity.

**Derived scope.** The measured C12 increase of $56(11)\%$ and the duration-corrected model increase of $78.06\%$ remain distinct. A common rescaling cannot remove the difference. Pulse shaping changes the preparation while the orientation of each advancing Sphere persists.

**Dependency ruling.** Response kernel, mode access and duration. A common gain cancels. Both calculations retain a response law. The model discrepancy survives.

**Previously priced task.** Compare two time-reversed envelopes at one chosen excitation time. P, B, D = 2, 0, 2.

#### L38. Bosonic indistinguishability · §1019 · p. 2287

**Observation.** Vary photon arrival delay at a beam splitter and measure the Hong--Ou--Mandel coincidence dip [O7].

**Source.** V82 lines 7140 and 7792. Paired discussions start at 8292 and 41518. V52 §12 and O7.

**Inherited result.** Exchange and mode overlap give a definite coincidence law. An observed dip can estimate overlap. **Earlier residual.** Exchange sector or spin-statistics hypotheses, mode matching and port response.

**Geometric route.** W.3 Step 4 traces the two rotation closures to the McGucken transverse frame. Within the bosonic sector, project one input mark onto the other. The orthogonal fraction contributes incoherently. The matched alternatives have opposite splitter phases and cancel at balance. With intensity transmission $T$, reflection $R=1-T$ and squared overlap $s$, the result is $(1-s)(T^2+R^2)+s(T-R)^2$.

**Algebraic route.** For a lossless two-port convention the coincidence vector is $T f\otimes g-Rg\otimes f$ for normalized inputs. Its squared norm is $T^2+R^2-2TRs$. An orthogonal control gives $C_0=T^2+R^2$, hence $s=(C_0-C)/(1-C_0)$ provided $TR>0$. A separate splitter ratio is unnecessary.

**Derived scope.** The two calculations share exchange symmetry. W.2 supplies covariance, W.5 the free-expansion vacuum and W.6 the spectral condition in the stated field construction. W.3 invokes the spin-statistics theorem. A single rotation character by itself is not an exchange proof. See the source discussion below.

**Dependency ruling.** Bosonic sector and a lossless two-port response. A reference coincidence removes splitter imbalance. Neither route proves exchange independently. See §1021 and the W.3 source check.

**Previously priced task.** Sample a Hong--Ou--Mandel contrast at zero and reference delay with independent sources. P, B, D = 4, 0, 4.

#### L39. Vacuum fluctuations · §1019 · p. 2287

**Observation.** Change the cavity around an emitter and measure its decay rate. The local mode density changes [O14].

**Source.** V82 lines 7141 and 7794. Paired discussions start at 8304 and 41526. V52 §12 and O14.

**Inherited result.** The measured rate constrains a combination of coupling and leakage. **Earlier residual.** Quantized cavity, vacuum, dipole coupling and leakage law.

**Geometric route.** In the McGucken vacuum account the absence of an initial registered excitation still permits transfer into a cavity mode. The normalized mode at the emitter has magnitude $V_{\rm eff}^{-1/2}$. Rotating the dipole gives a projection factor. A node or orthogonal orientation can suppress transfer without changing the propagation speed. In the resonant real plane $(A,iB)$ start at $(1,0)$. The initial transverse velocity is $g$. A small patch of initial conditions contracts in area at logarithmic rate $-\kappa/2$, since rotation preserves area and damping shortens just the second axis. These measurements separate the two parameters when coherent amplitudes are accessible.

**Algebraic route.** The one-excitation amplitudes satisfy $\dot A=-igB$, $\dot B=-igA-\kappa B/2$ with real $g$. Elimination gives $\ddot A+\kappa\dot A/2+g^2 A=0$. Two resolved amplitude poles obey $\kappa=-2(s_1+s_2)$ and $|g|=\sqrt{s_1s_2}$. For a double pole the multiplicity must be known.

**Derived scope.** This replaces a separately calibrated leakage rate by a second spectral datum under the model. A single slow pole gives one equation for two unknowns. W.5 supplies a vacuum candidate. It does not fix mirror loss or dipole orientation.

**Dependency ruling.** A normalized cavity mode and a damped one-excitation model. Geometric coupling and algebraic poles are complementary. Two poles price a different experiment from one waiting-time sample.

**Previously priced task.** Sample decay times at two cavity configurations. P, B, D = 2, 0, 2.

#### L40. Spinorial state representation · §1020 · p. 2288

**Observation.** Reconstruct a polarization ray on the Poincaré sphere [O8]. A two-component polarization state does not give the photon spin one-half.

**Source.** V82 lines 7142 and 7796. Paired discussions start at 8312 and 41532. M2 and XVII.8.

**Inherited result.** Three exact means also test purity in the two-mode sector. **Earlier residual.** Pure preparation or mixed state specification. The spatial sphere is distinct.

**Geometric route.** At a marked generator a nonzero coherent transverse pair modulo amplitude and common phase defines a ratio. Write it as $e^{i\phi}\tan(\theta/2)$ and use the reciprocal chart at the excluded pole. The resulting unit sphere describes rays in one transverse space. A varying unresolved label averages the corresponding unit vectors.

**Algebraic route.** For $\rho=(I+r\cdot\sigma)/2$ the two eigenvalues are $(1\pm |r|)/2$. Thus $\mathrm{tr}\rho^2=(1+|r|^2)/2$. In fact the missing squared length equals $\sum_{i,j}p_i p_j|r_i-r_j|^2/2$ for a mixture of unit vectors, by expansion.

**Derived scope.** This derives the purity criterion from calibrated means. The pure case requires all positive-weight components to have the same ray. A mixed mean does not determine the particular ensemble that produced it. The spatial McGucken Sphere supplies the propagation directions, the state sphere the internal coordinates.

**Dependency ruling.** Two complex amplitudes and access to means. The purity test removes a pure-state promise. The ensemble is not uniquely determined.

**Previously priced task.** Recover an unknown pure polarization ray by fixed binary axes without a hemisphere promise. P, B, D = 3, 0, 3.

#### L41. Geometric phase · §1020 · p. 2288

**Observation.** Close a polarization or propagation-direction circuit and compare with a reference arm [O15].

**Source.** V82 lines 7143 and 7798. Paired discussions start at 8324 and 41540. §931 item 37, E3 and V52 §8.

**Inherited result.** The manuscript already recorded the modulo-pi ambiguity after reversal. V81 restated this distinction. **Earlier residual.** Physical implementation of parallel transport and dynamical phase subtraction.

**Geometric route.** Transport a normalized transverse ray in the local chart $(\cos(\theta/2),e^{i\phi}\sin(\theta/2))$. Taking $i\langle u,du\rangle$ gives $-\sin^2(\theta/2)d\phi$. Its exterior derivative is minus half the area form. Integrating over an oriented spanning patch gives $\gamma=-\Omega/2$ modulo a turn, allowing chart changes.

**Algebraic route.** A cyclic product of successive overlaps cancels all vertex phases. With factors $\langle u_{j+1},u_j\rangle$ the fine-mesh phase has the same sign as the connection above. Matched measured phasors $e^{i(\delta\pm\gamma)}$ give ratio $e^{2i\gamma}$. Both $(\delta,\gamma)$ and $(\delta+\pi,\gamma+\pi)$ give the same original pair.

**Derived scope.** Reversal alone recovers the geometric angle modulo $\pi$. A calibrated dynamical reference or a continuous lift from a contracted loop resolves the branch. Orthogonal successive rays break the overlap construction. This experiment uses a state-space connection, distinct from an ordinary spatial rotation.

**Dependency ruling.** Parallel transport and matched dynamical phase. Reversal has a twofold ambiguity. Polygon overlap and curvature calculations use the same connection.

**Previously priced task.** Measure relative loop phase with a self-reference, two serial quadratures and known dynamical correction. P, B, D = 2, 0, 2.



### Twelve prior corrections retained in §1022

**L01. A point** — McWick localization at a Sphere interaction (2423, 2754, §920). Separate the existence of a record from its gain, efficiency and spatial resolution.

**L02. Extension** — McHuygens renewal and Second McGucken Law 1.50.2 (2127–36). Kinematic reach for unrestricted daughter directions. No probability or compulsory emission at each site follows from reach.

**L03. A sphere** — McHuygens renewal and Second McGucken Law 1.50.2 (2127–36). Kinematic reach for unrestricted daughter directions. No probability or compulsory emission at each site follows from reach.

**L10. Reciprocal generation** — McHuygens renewal and Second McGucken Law 1.50.2 (2127–36). Kinematic reach for unrestricted daughter directions. No probability or compulsory emission at each site follows from reach.

**L17. Regeneration at every event** — McHuygens renewal and Second McGucken Law 1.50.2 (2127–36). Kinematic reach for unrestricted daughter directions. No probability or compulsory emission at each site follows from reach.

**L19. Incomplete observation** — McWick records (2754) and collective McHuygens encounters (§995). Overlap fixes visibility in the pure two-label model even for correlated encounters. A loss of contrast alone cannot identify the cause.

**L24. Localized energy transfer** — McWick localization at a Sphere interaction (2423, 2754, §920). Separate the existence of a record from its gain, efficiency and spatial resolution.

**L32. Entanglement** — First McGucken Law 1.50.1 (2108–26). Shared resource ancestry is necessary in the independent-input local network. Two trusted perfect opposite correlations select the singlet (2152–58). Nonuniqueness applies to symmetry alone.

**L33. Nonlocal correlations** — QM 21.35 and N10a (2149–69, 4018–26). Normalized null chord predicts the equal-outcome frequency for the selected singlet and calibrated axes. Source degradation and a change of fundamental propagation are different tests.

**L34. No-signaling** — QM 21.32 (2167), First and Second Laws (2108–36). Shared preparation and limits of relay explain the causal question. Completeness of the unread remote operation proves the marginal identity.

**L35. Statistical irreversibility** — McWick record formation (§920, 2423, 2754). A stored label, discarding its readout, and thermodynamic irreversibility require separate tests.

**L42. Measurement incompatibility** — McWick registration (§920) gives physical context. Compare ordered instruments on the same initial preparation. Selecting a recorded branch differs from averaging the output.


