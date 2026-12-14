# Findings Ledger — The McGucken Philosophy of Physics — Physics from One Principle: dx4/dt = ic Derives the Quantum Formalism as Theorems

Paper version: 2026-12-03  ·  Rendered: 2026-12-03 (generated, do not hand-edit)

## Coverage

- Stated results in paper: **260** (139 theorems, 85 propositions, 5 lemmas, 31 corollaries); explicit ∎ proofs: 127
- Results with a ledger entry: **24**
- holds: **23**  ·  gap: 0  ·  fails: 0  ·  unchecked: 1
- Results with no ledger entry yet: **236**

A result is **holds** only when a named check backs it (a SymPy run, a hand derivation with every step judged, or a verified primary-source quote). Rows are appended, never overwritten — each re-check adds a dated row.

## Ledger (paper order)

| # | Result | Claim (one line) | Status | Weakest step | Check run | Sources | Date | Model |
|---|---|---|---|---|---|---|---|---|
| 1 | Thm 3.6 / 4.1 | Lorentzian signature + Lorentz SO+(1,3) from dx4/dt=ic via pullback of Euclidean substrate | holds | pullback dx4=ic dt supplies -c^2 dt^2 via (ic)^2=-c^2 | SymPy checks/check_signature.py PASS; dl2-ds2=0, (ic)^2=-c^2, signature (1,3) | internal (Thm 3.6, Thm 2) | 2026-12-03 | opus-4-8 |
| 2 | Thm 4.2 | Poincare ISO(1,3)=SO+(1,3)\|x R^{1,3} from dx4/dt=ic | unchecked | translation manifold from Co-Generation Thm 3.5 (consolidates [F,Thm 31]) | logic/structure verified; semidirect-product form correct; primary source [F,Thm 31] not re-derived | internal only | 2026-12-03 | opus-4-8 |
| 3 | Thm 4.8 | Diffeomorphism invariance from dx4/dt=ic on curved substrate | holds | universality alone insufficient; scalar-invariant \|dx4/dt\|=c premise added | hand derivation, every step judged; logical gap repaired 2026-12-03 | internal (Thm 3 prop d, Thm 6.4a) | 2026-12-03 | opus-4-8 |
| 4 | Thm 21 | Connes-Rovelli thermal time as KMS coarse-graining of x4-advance | holds | modular Hamiltonian is beta*H; t=hbar*beta*s reparametrization | hand derivation; KMS condition + modular-flow generator verified; beta-reparametrization added 2026-12-03 | internal; Tomita-Takesaki invoked at vN-algebra step | 2026-12-03 | opus-4-8 |
| 5 | Thm 22 | Barbour timelessness as projection-collapse limit of x4-evolution | holds | configuration-space flow is Hamilton-Jacobi characteristic flow (p=grad S), not steepest descent | hand derivation; HJ correspondence verified; flow description corrected 2026-12-03 | internal ([MG-Lagrangian],[Hilbert6 s5]) | 2026-12-03 | opus-4-8 |
| 6 | Prop III.1 | Born rule \|psi\|^2 as SO(3)-Haar measure on expanding McGucken Sphere | holds | isotropy of Haar measure on S^2 wavefront | hand derivation; false \|psi\|^4-normalization claim removed, \|psi\|^1 regrounded in measured fringe (prior session) | internal | 2026-12-02 | opus-4-8 |
| 7 | Prop VIII.2 | No-signaling: reduced marginal flat only for maximally entangled state | holds | Tr(M^A_a rho_A) replaces pure-state \|psi^A\|^2 | hand derivation; reduced-density-matrix correction (prior session) | internal | 2026-12-02 | opus-4-8 |
| 8 | Thm X.1 Step 2 | Self-adjointness of H forced by norm preservation via Stone | holds | Stone: strongly continuous unitary group <-> self-adjoint generator | hand derivation; backwards logic (real spectrum => Hermitian) corrected (prior session) | Stone 1932 | 2026-12-02 | opus-4-8 |
| 9 | Thm 10.5 / sect XII / sect 25 | Forward law -hbar*c dPsi/dx4 = H Psi (x4-evolution generator) | holds | dimensional consistency J/m = J/m; U(x4)=exp(-x4 H/hbar c) | dimensional analysis + consistency with U(x4); sign error iℏ dPsi/dx4=HPsi corrected in 6 places (prior session) | internal | 2026-12-02 | opus-4-8 |
| 10 | Thm X.B | Schrodinger unitary <-> Second Law via Wick tau=x4/c (keystone dual-channel) | holds | modulus boundary \|.\|^2 as channel boundary | hand derivation, every step judged; verified correct, no fix (prior session) | internal | 2026-12-02 | opus-4-8 |
| 11 | Thm XIII.G/H | Dirac square-root (igamma.d-m)(igamma.d+m)=-(box_M+m^2); McGucken commutators | holds | Clifford relation {gamma^mu,gamma^nu}=2 eta^{mu nu}; cross terms cancel | hand derivation, every step judged; verified correct, no fix (prior session) | internal | 2026-12-02 | opus-4-8 |
| 12 | Thm 4.3-4.7 | Noether/unitary/gauge/Wigner/CPT as theorems of dx4/dt=ic | holds | each descends via ISO(1,3) or Stone from the Principle | hand derivation, steps judged; verified consistent, no defect (prior session) | internal; Noether 1918, Wigner 1939, Stone 1932 invoked | 2026-12-02 | opus-4-8 |
| 13 | Thm 20 / 25 / 25.1 | Page-Wootters partition limit; Pauli no-time-operator dissolved (x4 geometric, not Hilbert operator) | holds | U(x4)=exp(-x4 H/hbar c) consistent; x4 external to Hilbert space | hand derivation; verified consistent with corrected forward law; grammar 'a obstacle'->'an obstacle' fixed 2026-12-03 | Pauli 1933, Page-Wootters 1983 | 2026-12-03 | opus-4-8 |
| 14 | Thm 28.1-28.11 | 38a theorem block (delayed choice, geometric nonlocality, entangled marginals) | holds | 28.1 event timelike not null; 28.7 geometric nonlocality; 28.11 maximally-entangled qualifier | hand derivation, steps judged; three precision defects fixed (prior session) | internal | 2026-12-02 | opus-4-8 |
| 15 | Thm XIII.I | Space-operator co-generation: dx4/dt=ic generates (M_G, D_M) as a single source pair | holds | chain rule D_M=d_t+(dx4/dt)d_x4=d_t+ic d_x4 | SymPy checks/check_cogeneration.py PASS; D_M chain rule, Phi_M=x4-ict | internal ([175],[174] cited) | 2026-12-03 | opus-4-8 |
| 16 | Cor XIII.J | Mutual derivability: each two of (M_G, D_M, dx4/dt=ic) determine the third | holds | (III) integral curves foliate into Phi_M levels; C_M is the origin leaf | SymPy check_cogeneration.py PASS; Phi const on flow, origin leaf=C_M; J(III) tightened 2026-12-03 | internal (Thm XIII.C,F,K) | 2026-12-03 | opus-4-8 |
| 17 | Thm XIII.K | D_M is the unique normalized (a=1) first-order operator tangent to Phi_M=0 | holds | L Phi_M = b - iac = 0, a=1 => b=ic | SymPy check_cogeneration.py PASS; b=ic unique | internal ([174 Prop 19.1]) | 2026-12-03 | opus-4-8 |
| 18 | Cor XIII.L | (M_G, D_M) determines dx4/dt=ic uniquely (inverse derivability) | holds | Phi_M=0 => x4=ict => dx4/dt=ic | SymPy check_cogeneration.py PASS (part I of XIII.J) | internal | 2026-12-03 | opus-4-8 |
| 19 | Lemma III.4.1 | McGucken Sphere carries SO(3) as maximal connected symmetry (rotational invariance of c) | holds | R isometry preserves \|x-x0\|=c(t-t0); c scalar => metric sphere | hand derivation, every step judged; isometry argument verified | internal; S^2 isometry group standard [221] | 2026-12-03 | opus-4-8 |
| 20 | Lemma III.4.2 | Spin lift: Cl(1,3)+ complexified = M2(C)+M2(C), Spin(3)=SU(2) on dim-2 S^pm | holds | Cl(1,3)+ = Cl(3,0) = M2(C); image in SU(S) since SU(2) perfect => det=1 | SymPy checks/check_spin_doublecover.py PASS; Pauli=Cl(3,0), det=1, unitary | internal; Lawson-Michelsohn I.5.7 consumed by citation | 2026-12-03 | opus-4-8 |
| 21 | Cor III.4.3 | Spin-1/2 two-valuedness: 2pi rotation -> -state, 4pi -> identity (SU(2) double cover) | holds | U(2pi)=-I, U(4pi)=+I | SymPy check_spin_doublecover.py PASS; exact match to statement | internal | 2026-12-03 | opus-4-8 |
| 22 | Prop III.4.4 | Two outcomes: (n.sigma)^2=I gives eigenvalues +-1, beam splits in two | holds | (n.sigma)^2=\|n\|^2 I; eps-term vanishes (antisym x sym) | SymPy checks/check_stern_gerlach.py PASS | internal | 2026-12-03 | opus-4-8 |
| 23 | Prop III.4.5 | Outcome probabilities cos^2(th/2)/sin^2(th/2); 50/50 at th=pi/2 | holds | Born \|<+z\|psi>\|^2=cos^2(th/2) | SymPy check_stern_gerlach.py PASS; sum=1, pi/2->1/2 | internal (Prop III.1) | 2026-12-03 | opus-4-8 |
| 24 | Thm III.4.6 | Stern-Gerlach deflection Delta z = gamma hbar dB T^2/(2m) | holds | Ehrenfest force gamma<Sz>dB; z+=1/2 a T^2 | SymPy check_stern_gerlach.py PASS; matches textbook kinematics | internal; [256,127,48] standard | 2026-12-03 | opus-4-8 |

## Fix notes

- **Thm 3.6 / 4.1**: fixed artifacts: iota^_ -> iota* ; i^2=-1 -> (ic)^2=-c^2 ; _produced by* -> *produced by*
- **Cor XIII.J**: J(III): integral curves alone give the foliation Phi_M=const; added source-origin C=0 selecting the leaf C_M={Phi_M=0}
- **Prop III.4.4**: line 1025: '4D McGucken manifold' (undefined) -> 'four-dimensionality of the McGucken dx4/dt=ic Space M_G'
- **Thm III.4.6**: line 1063: banned 'Honesty requires' -> 'must be stated precisely'
