# What the McGucken Sphere gives mathematics

*A critical review of Elliot McGucken's Geometric Langlands V8, with a proposed extension from spherical transport to arithmetic modulo eight*

## The central judgment

The most interesting question in V8 is how much mathematics an observer could recover by performing operations on a single expanding front. Count its returns, transport a direction, compare two rays or forget the radius. Each operation retains different information. McGucken's best idea is to make the physical origin of those operations part of the mathematical question. That idea survives even when a theorem about their output is centuries old.

The paper is strongest where the answer can be computed twice. A quarter-turn on a marked plane and a signed power map on a punctured twistor line yield the same character that records splitting of primes in the Gaussian integers. The exact common information is just one bit on odd indices. Knowing exactly what the two descriptions share is a significant improvement over arguing from a resemblance between formulas.

## The opportunity missed in V8

V8 supplies a plane to carry its quarter-turn. The sphere itself already has an oriented tangent plane at each direction. A right spherical triangle made from three mutually perpendicular rays transports a tangent vector through precisely one quarter-turn. Its spin lift gives an eighth root of unity. This review works out the resulting arithmetic, including a test of what survives at the primes 5 and 13. It also proves why no single continuously chosen square grid can cover the entire sphere.

#### Assessment.

I recommend a substantial revision centered on this geometry. The strongest contribution is a physical interpretation and a precise synthesis of structures. There is a direct antecedent for the two-sheet map in Connes and Consani \[20, Proposition 7.5\]. The original claim about rotating all three spatial directions into one axis is impossible for a complex structure. These findings make the choice of the correct physical space for the imaginary unit decisive.

#### How to read this report.

Pages 2--5 examine the physical axioms and the complex structure. Pages 6--10 construct and test the spherical and spinorial extensions. Pages 11--16 compare prior art, reconstruction and Langlands claims. Pages 17--19 recover the expansion rate, construct minimal operator rings and set research priorities. References follow. All V8 pages refer to the 121-page edition dated 16 December 2026. Results introduced here are proposals of the reviewer. They are not attributed to the original manuscript.

# From a physical operation to an axiom

McGucken's earlier account \[1\] already treats fourth-dimensional advance as a physical event. Read V8 in that spirit. Its starting object is the family of expanding spheres issuing from every event, with time orientation and a mode whose wavelength calibrates action. Replacing that object by a derivative of a coordinate abbreviation would remove the very claim under examination.

At a marked event in a local rest frame write $R=c\Delta t$, $\mathbf x=R\mathbf n$ and $\|\mathbf n\|=1$. The distinction between a rule of physical preparation and a theorem of abstract mathematics matters throughout.

| Physical operation                 | Mathematical consequence                             | What enters the proof                                                                                    |
|:-----------------------------------|:-----------------------------------------------------|:---------------------------------------------------------------------------------------------------------|
| Join consecutive outward histories | An associative semigroup with zero-duration identity | Histories must be identified by total duration. A nonstationary medium can retain their order.           |
| Count complete returns             | Successor, zero, addition and repetition of blocks   | Fix one repeatable mode. Unbounded finite iteration is an idealization.                                  |
| Resolve perpendicular directions   | A real operator with $J^2=-I$                        | An oriented metric two-plane, available on each smooth spherical front.                                  |
| Compare neighboring rays           | A connection and a return rotation                   | The induced metric selects Levi-Civita transport if metric compatibility and zero torsion are required.  |
| Keep integral operations on $J$    | A copy of $\mathbb Z[i]$                             | Minimal unital ring closure. A particular physical lattice of states needs additional preparation rules. |
| Ignore inaccessible distinctions   | Quotients, factorization and reconstruction tests    | Specify the admissible histories and actual readings first.                                              |

#### Which axioms are really supplied?

The principle proposes a physical realization of several mathematical laws. It already speaks of a derivative, constant, direction and magnitude. Its ordinary formulation therefore uses mathematical resources. The rigorous ambition is to explain why selected structures recur in physics and to reconstruct them from a smaller operational vocabulary. It cannot simultaneously take real differentiation as primitive and claim to have constructed the real continuum without first reformulating the starting point.

Helmholtz's work on number and measurement \[6\] and Wigner's question about applicability \[7\] make useful comparisons. McGucken's more specific wager is that one particular physical object can account for several structures at once.

# Counting and continuous extension

## How far a physical model of arithmetic can go

Let $P$ consist of finite records built from an empty record and a single return $u$. Identify records by concatenation with the empty record and reassociation. Assume no other identifications. Then every term has a normal form $u^n$. To see uniqueness, assign length zero to the empty record, one to $u$, and the sum of lengths to a concatenation. Both allowed relations preserve this number. Existence follows by structural induction on the construction of a term.

Appending $u$ is injective, and the empty record has no predecessor. A subset containing the empty record and closed under appending $u$ contains every record by the defining finite construction. Replacing each occurrence of $u$ by a fixed block realizes multiplication. Replacement distributes over concatenation in its input. In the one-generator case replacing by blocks of lengths $a$ and $b$ together produces $na+nb$ letters, giving the other distributive law. The resulting semiring is the natural numbers.

#### What was proved.

This is a representation theorem, with induction supplied by the least closed set of records. The assumption that distinct lengths remain distinguishable matters. A four-state register can undergo arbitrarily many repetitions yet identify $n$ and $n+4$. No finite physical experiment establishes unrestricted induction. The return count is a richer record than the recurring state.

## A useful countermodel for continuity

In a scalar model take durations and radii rational, with $c=1$ in chosen units. Concatenation, order, subdivision into any positive integer number of equal parts and the radius law all hold. Yet the bounded set of positive rationals with square less than two has no rational least upper bound. Any proposed rational bound with square above two can be slightly decreased, and any rational below the cut can be slightly increased. Equality is impossible by the parity argument for $\sqrt2$. A completeness principle must therefore enter somewhere. This countermodel concerns the scalar operations only, not full rotational symmetry on a smooth sphere.

#### A productive reading of co-generation.

Continuous length and return count are complementary. Writing $\ell=\lambda(N+r)$ with $0\le r<1$, one gets a carry $\lfloor r_1+r_2\rfloor$ on concatenation. The ordered pair of count and residual phase recovers the history length. V8's inclusion of that carry is a particularly good example of a physical choice correcting a tempting but false algebraic law.

# Where the imaginary unit can live

V8 §2 recalls a stronger claim than its later, correct plane calculation requires. It proposes a tangent endomorphism rotating the spatial three-slice into the fourth axis. Three tests locate the difficulty precisely.

#### Rank.

If $J^2=-I$ on a real four-space then $J^{-1}=-J$. Its restriction to any three-dimensional subspace is injective, hence has three-dimensional image. That image cannot lie on a line. A choice of one spatial ray at a time is a different, viable construction.

#### Isotropy.

Let $V=\mathbb Rt\oplus\mathbb R^3$ with rotations fixing $t$. If an endomorphism commutes with all spatial rotations, $Jt$ must be rotation invariant. Hence $Jt=at$ with $a$ real, so $J^2t=a^2t\ne-t$. There is no such isotropic real complex structure on the entire spacetime tangent representation. This argument does not exclude noncanonical complex structures on a real four-space.

#### Metric.

If $J$ were orthogonal for a Lorentz metric of index one, a timelike vector $v$ and $Jv$ would be independent timelike vectors of equal norm. Orthogonality and $J^{-1}=-J$ give $g(v,Jv)=-g(Jv,v)=0$. They would span a negative definite plane, contradicting index one. The Lorentzian Hodge star on two-forms, in contrast, has square $(-1)^{2(4-2)+1}=-1$ with this convention \[12\].

| Carrier           | Available operation                         | Interpretation                                                            |
|:------------------|:--------------------------------------------|:--------------------------------------------------------------------------|
| Spacetime tangent | No rotation-invariant $J$ of this kind      | Preserve the expanding geometry. Replace the rank claim.                  |
| Wavefront tangent | $\mathbf n\times v$                         | Geometric quarter-turn requiring no preferred meridian.                   |
| Two-forms         | Lorentzian Hodge star                       | Duality operation with a different domain and orientation data.           |
| Spinor doublet    | $j(u,v)=(-\bar v,\bar u)$                   | Antilinear quaternionic lift. It anticommutes with multiplication by $i$. |
| Quantum states    | Phase multiplication or a derived structure | Requires a state-space model and an intertwining law \[8--11\].           |

The revision should specify maps $T$ with $TJ_1=J_2T$ wherever it identifies two realizations. Sharing a symbol does not provide such a map.

# What selects a complex structure?

## A counterexample to the Stone inference

V8 invokes the uniqueness of a generator to select one member of a hyperkähler sphere. Stone's theorem \[11\] assigns a self-adjoint $H$ to a strongly continuous unitary group on a specified complex Hilbert space, with $U(t)=e^{-itH}$. In the alternative convention $e^{tA}$ the generator is skew-adjoint. Uniqueness at fixed complex structure does not imply uniqueness of the complex structure.

Use the real Euclidean space $\mathbb H$. For every unit imaginary quaternion $u$, left multiplication $L_u$ squares to $-I$. Let $U(t)$ multiply on the right by $\cos t+\mathbf i\sin t$. This nonconstant orthogonal group commutes with every $L_u$ by associativity. For each choice $J=L_u$ it is unitary for the associated complex inner product. Its real generator $A=R_{\mathbf i}$ is skew-adjoint, and $H_J=JA$ is self-adjoint since $A$ and $J$ commute and are skew-adjoint. Thus $A=-JH_J$ for every choice. The entire two-sphere survives the same evolution.

## A genuine selection theorem with an added condition

In finite real dimension suppose $A$ is invertible and skew-adjoint. Set $D=(-A^2)^{1/2}$ by the positive spectral square root. It commutes with $A$. Then $J=-AD^{-1}$ is orthogonal, $J^2=-I$, and $A=-JD$. If $A=-J'H$ with $J'$ orthogonal complex, $H$ positive definite and commuting with $J'$, then $H^2=-A^2$. The unique positive root gives $H=D$ and $J'=J$. Zero modes would leave a free subspace. Selecting the sign of the generator convention selects the sign of $J$.

This proof is a possible replacement for the recalled lemma, subject to its added assumptions. Even then the selected structure must be shown to lie in the claimed hyperkähler family. In the example above right multiplication is generally outside the sphere of left multiplications. Moretti and Oppio \[9,10\] give much closer precedents for physically selecting a complex structure than generic accounts of complex exponentials. They use representation-theoretic and spectral conditions. McGucken's opportunity is to specify which of those conditions the expansion and measured flux actually enforce.

# A quarter-turn intrinsic to the front

*Proposed development of V8 §§2, 7 and 11.* Fix an event, a local observer, an orientation of three-space and a round front of radius $R>0$. At the point $R\mathbf n$ identify the tangent plane with $\mathbf n^\perp$. Define $$J_{\mathbf n}v=\mathbf n\times v .$$ The vector triple product gives $J_{\mathbf n}^2v=-v$. The operator preserves length, and $v,J_{\mathbf n}v$ is positively oriented. Those two properties uniquely specify the positive orthogonal quarter-turn. For $Q\in SO(3)$, $J_{Q\mathbf n}Qv=QJ_{\mathbf n}v$. Scaling $R$ does not change the operator under radial identification. This is the classical oriented-surface construction \[13\] applied to every front. It establishes an equivariant family on the whole sphere without a chosen tangent vector field.

## Transport theorem

Choose any unit $a\perp\mathbf n$ and put $b=\mathbf n\times a$. Join $\mathbf n,a,b,\mathbf n$ by the three shorter great-circle arcs. Let $H$ be the Levi-Civita parallel transport around the triangle. Then $$\boxed{H=J_{\mathbf n}\quad\text{for every such }a\text{ and every }R>0.}$$ On an arc from orthogonal unit vectors $x$ to $y$, parametrize the direction by $x\cos t+y\sin t$. Its unit tangent has derivative purely normal to the sphere and is parallel. The fixed normal to the plane of the arc is also parallel. The resulting transport sends $y$ at $x$ to $-x$ at $y$ and fixes $x\times y$. Applying this rule successively gives

| Start | At $a$       | At $b$       | Back at $\mathbf n$ |
|:------|:-------------|:-------------|:--------------------|
| $a$   | $-\mathbf n$ | $-\mathbf n$ | $b$                 |
| $b$   | $b$          | $-a$         | $-a$                |

Thus $H$ has the claimed action on a basis. Reversing the path inverts it. This elementary transport example appears in differential geometry \[14\]. Its role here is to give a geometric realization of the operation that V8 samples in time.

#### The physical question left over.

A ray propagating radially does not itself circumnavigate this triangle. A comparison of different directions on a front requires a transport prescription or an apparatus that implements one. This construction is an intrinsic geometric comparator, with an experimental interpretation still to establish.

# One octant, two phases

*The projected spherical octant has vertices $\mathbf n,a,b$. Its positive spin phase $\zeta_8$ squares to the tangent quarter-turn $i$.*

The eight congruent octants cover the sphere up to boundaries. The area of one is $\pi R^2/2$, so its solid angle is $\Omega=\pi/2$. In the connection convention of V8 §3 the Hopf curvature is $F=\frac12\sin\theta\,d\theta\wedge d\varphi$. Integrate on the octant with $0\le\theta,\varphi\le\pi/2$. In the regular northern gauge $A_N=(1-\cos\theta)d\varphi/2$, parallel transport for $d-iA_N$ gives $$h=\exp\left(i\oint A_N\right)=\exp\left(i\int F\right)
 =e^{i\pi/4}=\frac{1+i}{\sqrt2},\qquad h^2=i.$$ The diagonal direction has equal components by reflection and unit norm. In the opposite charge convention the phase is conjugated. This is the familiar half-solid-angle geometry \[15\]. The spin phase has order eight while the transported tangent rotation has order four. Two lifts of a final rotation differ by sign. The connection and the path fix the lift used here.

#### A particularly revealing equality.

With these conventions $\arg h=\beta(1)=\pi/4$. The same Gaussian integer $1+i$ normalizes the spin phase and satisfies $2=-i(1+i)^2$. Its norm is two. This connects the octant, the prime that ramifies and the beta value within a single calculation. It supplies a geometric reason to investigate this arithmetic. Equality of numbers alone does not force a physical mechanism for the reciprocal weights of the series.

# Gaussian operators without a global grid

## A canonical ring on every front

For each smooth oriented front send $a+bi$ to $aI+bJ$ as an endomorphism of its tangent bundle, where $a,b\in\mathbb Z$. This preserves addition and multiplication by $J^2=-I$. It is faithful since the two contributions on any unit vector are perpendicular. The metric and orientation are parallel for the Levi-Civita connection. Hence $J$ is parallel as well, because it is the unique positive metric quarter-turn. In particular transport along any path intertwines the two endpoint actions of the entire ring.

For $n\ge1$ the scalar $$s(n)=\tfrac12\operatorname{tr}(J^{-1}H^n)
     =\tfrac12\operatorname{tr}(J^{n-1})$$ is independent of a local basis. The traces of $I,J,-I,-J$ are $2,0,-2,0$. Thus $s(n)=\chi_{-4}(n)$ including zero for even $n$. No global choice of $v$ or point lattice is needed. This gives V8 a more economical construction of the invariant.

## Why a physical square grid is a stronger assertion

Suppose instead that a full square lattice varies continuously in every tangent plane. At each point choose locally one shortest direction $w$ of unit length. The alternatives are $i^kw$ for $k=0,1,2,3$, so $w^{\otimes4}$ is a well-defined nowhere-zero global section of $(TS^2,J)^{\otimes4}$.

In projective coordinates $z$ and $u=1/z$, the change of tangent coordinates is $du/dz=-1/z^2$. Its winding on the equator has absolute value two. Passing to the fourth tensor power multiplies the winding by four. A nowhere-zero section would trivialize that line, forcing zero winding because the two frame changes on disks would each extend without zeros. This contradicts the absolute winding eight. Equivalently the degree is eight in the usual complex orientation. With isolated defects their signed integer windings sum to eight, by adding the boundaries of small disks. Only when every defect has positive unit winding are there exactly eight defects. Related four-direction field obstructions are studied in \[16\].

#### Implication.

A globally defined Gaussian algebra of operations is compatible with the spherical symmetry. A globally smooth square lattice of physically distinguished tangent states is obstructed. This distinction sharpens V8 §7.A and keeps the arithmetic construction intact. The obstruction concerns the tangent bundle. It need not apply to an independently supplied trivial internal mode bundle.

# The spin lift remembers more arithmetic

*Proposed extension of the four-way identity.* Put $\zeta=h=e^{i\pi/4}$. For odd $n$ compare powers of the spin holonomy by $$A(n)=\frac{\zeta^n+\zeta^{-n}}{\zeta+\zeta^{-1}},\qquad
 B(n)=\frac{\zeta^n-\zeta^{-n}}{\zeta-\zeta^{-1}}.$$ These compare real and imaginary components to their initial values. They are unchanged by simultaneous complex conjugation or by changing the lift from $\zeta$ to $-\zeta$ for odd $n$. Extend both by zero to even indices by the Dirichlet convention. This extension is a definition, since the displayed fractions at even indices need not vanish.

| $n\bmod8$ | $s(n)$ | $A(n)$ | $B(n)$ | Image of $(i,\sqrt2)$ |
|:----------|:-------|:-------|:-------|:----------------------|
| 1         | $+1$   | $+1$   | $+1$   | $(i,\sqrt2)$          |
| 3         | $-1$   | $-1$   | $+1$   | $(-i,-\sqrt2)$        |
| 5         | $+1$   | $-1$   | $-1$   | $(i,-\sqrt2)$         |
| 7         | $-1$   | $+1$   | $-1$   | $(-i,\sqrt2)$         |

The rows follow by taking powers of $(1+i)/\sqrt2$. The odd residue group is generated by $3,5$ with squares one and product seven. Thus each sign column is multiplicative. They are precisely the quadratic characters $\chi_{-4},\chi_8,\chi_{-8}$, with $B=sA$. The latter two distinguish 1 and 5 and cannot factor modulo four.

#### Galois verification.

Since $\zeta^2=i$, $\zeta+\zeta^{-1}=\sqrt2$ and $\zeta-\zeta^{-1}=i\sqrt2$, the field is $\mathbb Q(i,\sqrt2)$ of degree four. Its four sign choices give exactly the four actions $\zeta\mapsto\zeta^n$. At an odd prime the polynomial $X^4+1$ is separable modulo $p$, and its four roots remain distinct since their differences have norm supported at two. Equivalently the polynomial discriminant is $256$ by the product of $4x^3$ over the roots. Frobenius therefore raises $\zeta$ to $p$ \[21,24,42\]. The normalized readings are its signs on the three quadratic subfields.

#### Reconstruction.

$s$ alone recovers the odd class modulo four. The pair $(s,A)$ recovers the entire odd class modulo eight. One extra bit is available under the spin-lift assumption. This is a concrete instance of V8 §8.R in which an additional physical reading changes the quotient.

#### Computational check.

For each of the 1,228 odd primes below 10,000 I checked the three columns against the Legendre symbols of $-1,2,-2$, respectively, and the real spin column against $2^{(p-1)/2}\bmod p$. All agreed. The residue-class proof above covers every odd prime.

# Three special values from the same octant

The angular and spin readings suggest a controlled extension of the beta calculation. The formulas are classical Dirichlet values. The contribution proposed here is to identify exactly which readings of the sphere produce their coefficients.

For a periodic mean-zero sign sequence $a$ of period $m$, set $P_a(x)=\sum_{r=1}^m a(r)x^{r-1}$. Summing $N$ blocks and integrating term by term gives $$\sum_{k=1}^{mN}\frac{a(k)}k
 =\int_0^1\frac{P_a(x)}{1-x^m}(1-x^{mN})\,dx .$$ Since $P_a(1)=0$, the quotient extends continuously to $1$. The error is at most its supremum norm divided by $mN+1$. The remaining incomplete block contributes at most $m/(mN+1)$ for signs of magnitude at most one. This proves the full series identity without rearranging conditionally convergent terms.

| Reading            | Integrand after cancellation | $L(1)$                  |
|:-------------------|:-----------------------------|:------------------------|
| Tangent $s$        | $1/(1+x^2)$                  | $\pi/4$                 |
| Spin real $A$      | $(1-x^2)/(1+x^4)$            | $\log(1+\sqrt2)/\sqrt2$ |
| Spin imaginary $B$ | $(1+x^2)/(1+x^4)$            | $\pi/(2\sqrt2)$         |

For example $P_A=1-x^2-x^4+x^6=(1-x^2)(1-x^4)$. The other rows follow from the same table. The first integral is $\arctan(1)$. For the second and third rows respective antiderivatives on $0\le x<1$ are $$\frac1{2\sqrt2}\log\frac{1+\sqrt2x+x^2}{1-\sqrt2x+x^2},
 \qquad
 \frac1{\sqrt2}\arctan\frac{\sqrt2x}{1-x^2}.$$ Differentiating verifies each expression. At $x=1$ the logarithm's argument tends to $(1+\sqrt2)^2$, while the arctangent tends to $\pi/2$.

#### Why the logarithm matters.

$1+\sqrt2$ is a unit with norm $-1$, since $(1+\sqrt2)(1-\sqrt2)=-1$. The same lift that yields angular constants also provides a real quadratic unit. This makes the proposed $e,i,\pi$ discussion mathematically more informative. The elementary integrals explain the numbers. A physical law selecting the weights $1/n$ remains separate from the mechanism producing the signs.

#### Check.

Numerical quadrature of the three integrands agreed with all three expressions to 40 decimal places. General background on periodic Dirichlet series appears in \[43\]. The higher special values considered in \[44\] concern a different calculation.

# The closest mathematical precedents

| V8 topic                        | Closest work and overlap                                                                                                             | Distinct contribution or limit                                                                                                                       |
|:--------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------|
| Complex structure of the front  | Oriented Riemannian surfaces carry a quarter-turn \[13\]. The Lorentz group acts conformally on the celestial sphere \[17\].         | The McGucken reading places one such front at every emission event and asks which arithmetic survives its expansion.                                 |
| Twistor line across disciplines | Woit \[18\] explicitly juxtaposes spacetime and arithmetic twistor lines. Scholze \[19\] develops the archimedean setting.           | The proposed physical source is more specific. An isomorphism of bare projective lines alone cannot determine its real structure or dynamics.        |
| Two sheets and odd powers       | Connes and Consani \[20\], Proposition 7.5, give the same coordinate pair, power on the label, quotient return, and signed odd maps. | Attribute the construction directly. V8's compact comparison of the normalized logarithmic pullback with a physical reading is the useful synthesis. |
| Gaussian splitting              | Gaussian prime factorization \[22\], cyclotomic Frobenius \[21,24\] and quadratic class numbers \[23\] supply the arithmetic.        | V8 organizes these through integral perpendicular operations. The splitting law and the value $\pi/4$ are classical.                                 |
| Cyclotomic physics              | Bost and Connes \[25\] construct a quantum statistical system involving zeta and cyclotomic symmetry.                                | McGucken starts with a proposed spacetime front. No comparable equilibrium construction is needed for the sign identity.                             |
| Spin and finite groups          | Unit quaternions and finite rotation groups \[28\] supply the binary dihedral machinery.                                             | V8 uses a specific cubic to detect information lost by the Gaussian sign. The matrices themselves are standard.                                      |

#### Priority assessment.

I did not locate the exact physical package of an expanding McGucken mode, normalized logarithmic pullback, prime splitting and reconstruction criterion in one earlier source. That supports describing the package as distinctive in this comparison. It does not establish global priority. In particular, V8 gives the URL for \[20\] near its end, but the source should be named at the construction in §11.B and in the abstract.

# What is independent in the four-way identity?

On the punctured projective line write $\eta=dz/z$. For $f(z)=az^k$ with $a\ne0$ and integer $k\ne0$, $f^*\eta=k\eta$. The coefficient $a$ disappears. This proves V8's logarithmic identity immediately from the signed maps of Connes and Consani \[20\]. The sign is the induced action on the two marked poles. The integer $k$ also counts winding on a loop around zero, since $\int f^*\eta=2\pi i k$ on the unit circle.

#### A converse.

Any nonzero rational function with $f^*\eta=k\eta$ has this form. The logarithmic derivative of $f/z^k$ is zero, so on the complement of the finite set of zeros and poles the quotient is constant. The rational identity then holds everywhere. If $f$ also commutes with $\sigma(z)=-1/\bar z$, substitution gives $|a|^2=(-1)^{k+1}$. Thus $k$ is odd and $|a|=1$. Even these data leave a circle of possible coefficients. The readout cannot reconstruct the exact signed map outside the prescribed family.

| Route          | Input                                                              | What the calculation establishes                                                                     |
|:---------------|:-------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------|
| Physical phase | Marked $J$ and count $n$                                           | $\frac12\operatorname{tr}J^{n-1}$, a real scalar independent of frame.                               |
| Twistor map    | Sheet labels, power $j^n$, pole exchange                           | Magnitude $n$ and the same sign. The power on labels contains the order-four input.                  |
| Algebraic      | Integral operator algebra reduced at $p$                           | Frobenius on the trace-zero line is multiplication by $(-1)^{(p-1)/2}$.                              |
| Automorphic    | Unit character at two, odd parity at infinity and odd local values | V8 proves descent to the idele class group. The odd prime values were specified in the construction. |

The four calculations verify compatibility. They do not supply four independent determinations of an unknown sign. A more demanding independence test would derive the lift on labels from a physical transport law that does not presuppose how $j$ transforms. The alternative $(z,j)\mapsto(z^n,j)$ in V8 is an excellent control. It retains the odd composition law but loses the negative signs.

# Physics before the formalism

| Precedent                       | What it already supplies                                                                     | What to ask of the McGucken proposal                                                                                                        |
|:--------------------------------|:---------------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------|
| Minkowski \[2\]                 | Event geometry, cones and the imaginary-time notation.                                       | What observable identifies the active expansion independently of its integrated coordinate description?                                     |
| Huygens \[3\]                   | Secondary spherical propagation from elements of a wavefront.                                | An eventwise physical source and action calibration are stronger hypotheses. Which equation fixes propagation and any interior tail \[38\]? |
| Ehlers, Pirani and Schild \[4\] | Physical light and fall trajectories constrain spacetime geometry.                           | Derive which metric scale, connection and dynamics follow once the null structure is known.                                                 |
| de Broglie \[5\]                | A particle-associated phase tied to physical action.                                         | Resolve the quarter of a return, explain phase comparisons between rays and distinguish them from whole-cycle counts.                       |
| Goyal, Knuth and Skilling \[8\] | Operational composition rules and pairs of real numbers lead to complex amplitudes.          | Provide the operational map from spherical transport to joint and alternative measurement histories.                                        |
| Moretti and Oppio \[9,10\]      | Complex structures selected under specific Poincaré representation and spectrum assumptions. | State which positivity, irreducibility and covariance properties are independently derived for the measured modes.                          |
| Berry \[15\]                    | Geometric phase of transported eigenstates.                                                  | Identify the connection physically and separate path dependence from the dynamical phase.                                                   |

#### A check on the proposed uniqueness of two channels.

V8 §8 compares the algebraic and geometric channels with Maxwell theory. In vacuum on oriented four-dimensional Lorentz space the equations $dF=d{*F}=0$ imply invariance under $F\mapsto F\cos u+{*F}\sin u$ since $*^2=-1$. In a flat inertial frame Faraday's and Ampère's laws and $\nabla\cdot E=0$ imply $\partial_t^2E=-c^2\nabla\times(\nabla\times E)=c^2\Delta E$. There is both symmetry and propagation. This refutes a coarse single-channel classification. It does not exhibit two derivations of all quantum mechanics and gravity from Maxwell theory. The meaningful comparison counts independent routes to the same endpoint with their inputs disclosed.

# Co-generation as an exact question

V8 §8.R is an important correction. Given surjections $f:P\to A$ and $g:P\to B$, the common source always determines a relation, the image of $(f,g)$. It is the graph of a map from $A$ precisely when $f(p)=f(q)$ implies $g(p)=g(q)$. It is the graph of a bijection precisely when the reverse implication also holds. To prove this, define the map at $a$ using $g$ of any preimage. The first condition is well-definedness and the second is injectivity. Surjectivity follows from $g$. This is the familiar quotient principle \[26\]. The merit of V8 is to use it on the actual quantities that a proposed physical dynamics erases.

| Records being compared          | What is recovered                                   | What fails                                                           |
|:--------------------------------|:----------------------------------------------------|:---------------------------------------------------------------------|
| Radius and area                 | Each determines the other on $R\ge0$.               | Signed time is lost if both orientations are allowed.                |
| Phase and count                 | Their pair determines length at fixed wavelength.   | Either one alone loses information.                                  |
| Degree and odd signed map       | Degree specifies the map inside V8's chosen family. | A free phase coefficient is invisible to the logarithmic derivative. |
| Normalized sign and odd residue | A bijection of the two observed images modulo four. | The entire prime or the entire Galois element is lost.               |
| Tangent and spin signs          | The pair recovers the odd class modulo eight.       | More general Frobenius classes still need extra data.                |

#### The category claim.

For full essentially surjective functors on ordinary categories, quotient each set of parallel arrows by the common kernel equivalence. Functoriality makes this compatible with composition. Each induced functor is fully faithful and essentially surjective, giving an equivalence after choosing quasi-inverses. This validates V8's conditional argument. The projections from the one-object category of $C_2\times C_2$ to $C_2$ have different kernels even with identical targets. Hence target equivalence does not imply compatibility with a specified physical source.

An equivalence $T:A\to B$ always supplies a formal span $(1_A,T)$. What the McGucken question adds is independent physical meaning for $P$ and its operations. The retained universal ranking in §8.6 and its use in §10 should be replaced by a test of this extra content. The need to prove a comparison functor does not decide whether a common origin exists.

# The first noncommuting test

## What happens to five and thirteen?

For the roots of $X^3-2$, the permutation representation minus the constant line has trace equal to the number of fixed roots minus one and determinant equal to permutation sign. At five, cubing is bijective on the four nonzero residues, so the cubic has one root. At thirteen a cube has fourth power one, whereas $2^4=3\bmod13$. There is no root. The determinant polynomials on the two-dimensional plane are respectively $1-T^2$ and $1+T+T^2$. Yet $5\equiv13\bmod8$. The spin extension on page 9 also fails this test. To see the additional information it actually provides, compare $5$ with $17$ instead. Their tangent signs agree and their $A$ signs differ.

#### Correction to a tempting inference.

The order-eight phase gives a finer abelian quotient. It still cannot supply a representation whose image is noncommutative by a group homomorphism from that quotient. The realization by quaternionic conjugation in V8 §12.B is mathematically sound. Assigning the conjugacy class to each prime is the additional arithmetic work.

## A closer companion to the Gaussian construction

Consider $X^4-2$ as a second test. This is a known dihedral Artin example \[27\]. It preserves the order-four action. Put $\alpha=\sqrt[4]2>0$. By Eisenstein at two, $\mathbb Q(\alpha)$ has degree four. It is real, so adjoining $i$ gives degree eight and the splitting field. Over $\mathbb Q(i)$ the four conjugates are $i^k\alpha$. Let $r$ send $\alpha$ to $i\alpha$ fixing $i$, and let $s$ be complex conjugation. Then $srs=r^{-1}$. Represent them by a quarter-turn and reflection of the square. This representation is irreducible over $\mathbb C$ since the reflection exchanges the two eigenspaces of the quarter-turn. Its determinant is exactly the action on $i$, so at odd primes it retains V8's character.

For $p\equiv1\bmod4$ Frobenius fixes $i$, and its action on the reduced root satisfies $\alpha^p/\alpha=2^{(p-1)/4}$. At 17 this is $-1$, while at 73 it is $+1$ since $2^9\equiv1\bmod73$. The traces are $-2,+2$ despite identical odd residue classes modulo eight. This gives a second control. The norm $N(1+i)=2$ motivates the polynomial but does not uniquely force it.

# What the eight branches establish

| Branch                | Successful calculation                                                          | What a full derivation needs                                                                                                               |
|:----------------------|:--------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------|
| Connections           | $A=iH$ is skew-Hermitian for Hermitian $H$.                                     | Flatness requires $dA+A\wedge A=0$. V8 correctly supplies a counterexample in §4.A.                                                        |
| Differential modules  | $d-\alpha\,dz/z$ gives monodromy $e^{2\pi i\alpha}$.                            | Explain the punctures and residue. A smooth flat line on the entire sphere has trivial monodromy.                                          |
| Conformal theory      | The Laurent vector fields satisfy Witt brackets.                                | A state space, central extension and operator products. Only three global holomorphic vector fields survive the pole test.                 |
| Hitchin geometry      | Flatness across the spectral parameter yields the coefficient equations \[30\]. | Derive the gauge data and distinguish a parameter sphere from the moduli space.                                                            |
| Bundle moduli         | A length-one modification raises degree by one.                                 | Keep families and automorphisms. Unitary, reductive complex and arbitrary flat bundles have different classification statements \[29,30\]. |
| Representation theory | Integral weights and dual torus lattices.                                       | Derive nonabelian root data and their tensor categories.                                                                                   |
| Topology              | Unit Chern number, winding and compressed index with a specified sign.          | The degree-one Hopf connection is curved. It cannot double as a smooth flat spectral line.                                                 |
| Arithmetic            | One explicit quadratic Galois and idele class pair.                             | Recover more than a single character and derive the selection law for prime actions.                                                       |

Kapustin and Witten \[31\] are the indispensable physical comparison. Their account uses twisted four-dimensional gauge theory \[39\], duality, branes and line operators to address geometric Langlands. McGucken aims to explain the provenance of several of those ingredients from a simpler front. The endpoints must be compared at equal precision.

Arinkin and Gaitsgory \[32\] supply the singular-support formulation. The characteristic-zero series \[33,34,40\] addresses a categorical equivalence. Later work \[35\] establishes a partial positive-characteristic result. A subsequent preprint \[36\] claims the restricted equivalence under specific hypotheses. Cite these with their scope and distinguish them from unrestricted arithmetic reciprocity. A useful independent perspective is \[37\]. The 2024 proof's scope alone does not establish priority or explanatory superiority for another programme.

# Which observation detects the expansion?

The distinction between $x_4=ict$ and the active McGucken Principle is central to the paper. Here is a quantitative way to protect that distinction. Consider any differentiable family of round fronts with common center, parameterized in one local physical frame by a calibrated time $t$. For $R(t)>0$ let $K$ be intrinsic Gaussian curvature and let $\Theta_t$ denote fractional area growth of a fixed angular patch per unit time. The latter is related to, but depends on the choice of parameter in, optical expansion \[45\].

#### Proposition.

With units fixed, the pair $(K,\Theta_t)$ determines radius and signed radial speed. In particular the expanding model obeys $$R=K^{-1/2},\qquad
 \dot R=\frac{\Theta_t}{2\sqrt K},\qquad
 \boxed{\frac{\Theta_t}{2c\sqrt K}=+1.}$$ Indeed the metric on the front is $R^2$ times the unit round metric. Both principal curvatures have magnitude $1/R$ with the same sign, hence $K=1/R^2$. For a patch of fixed solid angle $\Delta\Omega$ its area is $R^2\Delta\Omega$, so $\Theta_t=d\log(\mathrm{area})/dt=2\dot R/R$. Substitution proves all three statements when $\dot R=c$. Conversely the boxed relation on a connected time interval gives $R=ct+C$. An identified vertex $R(t_0)=0$ fixes $C=-ct_0$.

| Front at the same radius | Octant holonomy | $\Theta_t/(2c\sqrt K)$ |
|:-------------------------|:----------------|:-----------------------|
| Expanding at $c$         | $J_{\mathbf n}$ | $+1$                   |
| Stationary               | $J_{\mathbf n}$ | $0$                    |
| Contracting at $c$       | $J_{\mathbf n}$ | $-1$                   |
| Expanding at $v>0$       | $J_{\mathbf n}$ | $v/c$                  |

The quarter-turn here is always defined using the outward spatial normal, independently of the sign of $\dot R$. Time reversal can therefore preserve the arithmetic while changing the dynamical record. This is the distinction that a purely angular derivation misses.

The result is an elementary kinematic consistency condition, also satisfied by ordinary expanding light fronts in flat spacetime. General fronts can have shear and curvature corrections. A null generator has no proper-time clock, and rescaling its parameter changes $\Theta$. The time used here belongs to the stated observer. No new gravitational field equation or empirical distinction from ordinary null propagation follows.

# A constructive programme for physical axioms

## Which statements can be made exact?

The source of the paper's ambition is the reversal of a familiar order of explanation. Often one starts with complex vector spaces, a field of scalars and a geometric manifold, then uses them to model observations. Here one starts with physically repeatable comparisons and asks for the smallest mathematics closed under them. This is a good research strategy because closure and reconstruction have explicit failure tests. It is complementary to Hilbert's call for the axiomatic treatment of physics \[46\].

#### An exact minimality statement.

At one front let $H$ be positive octant transport. Allow addition, additive reversal, composition and identity of endomorphisms. Evaluation $X\mapsto H$ defines a surjection from $\mathbb Z[X]$ onto the least ring of allowed operators. Divide an arbitrary integer polynomial by the monic $X^2+1$ to obtain remainder $a+bX$. If its evaluation vanishes, applying to a unit tangent vector gives an orthogonal sum of squared length $a^2+b^2=0$. Both vanish. The kernel is exactly $(X^2+1)$. Thus the universal ring is $\mathbb Z[i]$. This parallels classical complex multiplication \[41\] while using a specified physical operation.

With a spin lift $h=e^{i\pi/4}$ the same argument gives kernel $(X^4+1)$. Indeed substituting $Y+1$ gives $Y^4+4Y^3+6Y^2+4Y+2$, irreducible by Eisenstein at two. A rational polynomial of smaller degree cannot vanish at $h$. Division by the monic polynomial again preserves integral coefficients. The minimal operator ring is now $\mathbb Z[\zeta_8]$. Its real part includes $\sqrt2=h+h^{-1}$.

#### A sharp contrast.

Adding and composing integral multiples of the spin operation destroys the two-dimensional lattice interpretation. In the complex embodiment $\mathbb Z[\zeta_8]$ contains $(\sqrt2-1)^k$ for every positive integer $k$. These nonzero elements tend to zero. More strongly it is dense in $\mathbb C$, since each such real step and its multiple by $i$ generate an arbitrarily fine square grid. This is a direct warning against equating integer iteration with a discrete set of all possible amplitudes. The eight-element phase orbit itself remains finite.

The choices must be stated honestly. Composition of transports is physical in the model. Addition and reversal of operators require a linear superposition or subtraction rule. If only sequential execution is admitted, the result is a finite cyclic group, not the full ring. Proving how the measurement protocol supplies the permitted operations is a concrete next step toward the axiomatic promise.

# What I would ask the author to develop

#### First. Make the sphere indispensable.

The present arithmetic proof still works if an abstract quarter-turn matrix is substituted for the whole expanding geometry. The octant calculation makes directions and curvature participate. To go further, identify an observable that changes if the same surface is held fixed. On a round front of radius $R$, Gaussian curvature is $1/R^2$ and octant area is $\pi R^2/2$. Their product is constant. Static and expanding spheres have the same angular holonomy. This exact cancellation both explains universality and makes the sign blind to the expansion speed.

#### Second. Separate a geometric phase from a dynamical one.

For an independently calibrated speed and wavelength the proposed phase increment in time $\Delta t$ is $2\pi c\Delta t/\lambda$. For the chosen spin connection the octant phase is $\pi/4$. They coincide modulo $2\pi$ precisely when $c\Delta t/\lambda=1/8\bmod1$. A comparison at a duration chosen to enforce that equation tests calibration only. Specify how the clock, path and mode are prepared independently. Reverse the loop while fixing the elapsed time. The geometric phase changes sign. A path-independent dynamical contribution remains fixed. For measured phases $\phi_\pm=d\pm g$, the ratio of phase factors determines $e^{2ig}$ and their product $e^{2id}$. Separate phase recovery requires a branch or continuous tracking. Ordinary geometric phase theory already anticipates these controls. A distinctive prediction must go beyond them.

#### Third. Make an explicit claim of authorship and scope.

I would use the following summary in a revised manuscript.

> The expanding McGucken Sphere suggests a physical origin for the operations of continuous extension, integer iteration and perpendicular transport. On a marked mode we compare the resulting arithmetic sign with the Connes--Consani odd action, Gaussian prime splitting and an explicit automorphic character. The common quotient can be reconstructed exactly. The question for the next stage is which transport and sampling laws the expanding front selects independently of our choice of apparatus.

#### Final assessment.

The most rewarding feature of the programme is its insistence that a mathematical operation should come with a physical account of what is done, what is measured and what is forgotten. The strongest mathematical opportunity is the globally defined Gaussian operator algebra on a sphere that cannot carry a global square grid. It gives precise content to the distinction between a law valid in every direction and a preferred choice of directions. That is worth developing as a focused paper even if the much broader Langlands programme remains open.

## Sources · Physical origins and complex structure

Scope as of 16 December 2026. The primary object reviewed is the supplied V8 manuscript. The comparison used papers, selected original passages, abstracts, indexed excerpts and expository sources. The links identify supporting texts and further reading. No claim of exhaustive worldwide priority or complete verification of every cited work is made.

**[1]** McGucken. Time as an Emergent Phenomenon. FQXi essay, abstract and original physical motivation. Indexed excerpt.  
<https://s3.amazonaws.com/fqxi.data/data/essay-contest-files/McGucken_Time_as_an_Emergen.pdf#page=1>

**[2]** Minkowski. Space and Time. Cologne address, 1908, Prasad translation.  
<https://en.wikisource.org/wiki/Space_and_Time_%28Prasad%29>

**[3]** Huygens. Treatise on Light. Chapter I, secondary wave construction.  
<https://www.gutenberg.org/files/14725/14725-h/14725-h.htm>

**[4]** Ehlers, Pirani and Schild. The Geometry of Free Fall and Light Propagation. Reprint of the 1972 work.  
<https://bpfoundations.org/plans/ehlers2012.pdf#page=2>

**[5]** de Broglie. On the Theory of Quanta. English translation, chapter on the phase wave.  
<https://fondationlouisdebroglie.org/LDB-oeuvres/De_Broglie_Kracklauer.pdf#page=16>

**[6]** Number and measure. Study of Helmholtz on mathematics, physics and psychology. PubMed record.  
<https://pubmed.ncbi.nlm.nih.gov/14560724/>

**[7]** Wigner. The Unreasonable Effectiveness of Mathematics in the Natural Sciences. Foundational comparison.  
<https://www.hep.upenn.edu/~johnda/Papers/wignerUnreasonableEffectiveness.pdf#page=1>

**[8]** Goyal, Knuth and Skilling. Origin of Complex Quantum Amplitudes and Feynman's Rules. Operational assumptions.  
<https://arxiv.org/abs/0907.0909>

**[9]** Moretti and Oppio. Quantum theory in real Hilbert space. Poincaré symmetry and uniqueness up to sign.  
<https://arxiv.org/abs/1611.09029>

**[10]** Moretti and Oppio. Quantum theory in quaternionic Hilbert space. Reduction under explicit representation hypotheses.  
<https://arxiv.org/abs/1709.09246>

**[11]** Harvard mathematics notes. Stone's theorem. Fixed complex space and generator.  
<https://abel.math.harvard.edu/archive/212_fall_02/handouts/stone.pdf#page=1>


## Sources · Geometry, transport and arithmetic

**[12]** Delphenich. Complex geometry and pre-metric electromagnetism. Bivectors and complex structure.  
<https://arxiv.org/abs/gr-qc/0412048>

**[13]** Uniformization text, chapter III. Riemann surfaces and Riemannian surfaces, p. 79. Positive quarter-turn.  
<https://www-fourier.univ-grenoble-alpes.fr/~py/Documents/Book-uniformization/Uniformization-2016.pdf#page=110>

**[14]** Andrews. Lecture 8, Connections. Spherical parallel transport, PDF p. 7.  
<https://maths-people.anu.edu.au/andrews/DG/DG_chap8.pdf#page=7>

**[15]** Berry. Quantal phase factors accompanying adiabatic changes. 1984. Geometric phases and spin.  
<https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry120.pdf#page=1>

**[16]** Quad Layouts --- Generation and Optimization. Direction fields, defects and index constraints.  
<https://diglib.eg.org/bitstreams/3f4c5915-3d48-49d0-bda3-1409899f1a68/download#page=45>

**[17]** From the Lorentz Group to the Celestial Sphere. Conformal action and null directions.  
<https://arxiv.org/abs/1508.00920>

**[18]** Woit. Notes on the Twistor Projective Line. Quaternionic structure and arithmetic analogy.  
<https://arxiv.org/abs/2202.02657>

**[19]** Scholze. Bourbaki exposition 1252. Twistor structures and the archimedean comparison.  
<https://www.bourbaki.fr/TEXTES/Exp1252-Scholze.pdf>

**[20]** Connes and Consani. The Absolute Twistor Line and the Geometry of compactified Spec Z. Proposition 7.5, PDF pp. 16--17.  
<https://arxiv.org/pdf/2609.00299#page=16>

**[21]** Sutherland. MIT 18.785, lecture 20. Frobenius and class field theory over the rationals.  
<https://math.mit.edu/classes/18.785/2015fa/LectureNotes20.pdf>

**[22]** Trinity College Dublin. Gaussian Integers, chapter 12. Prime factorization.  
<https://www.maths.tcd.ie/pub/Maths/Courseware/NumberTheory/GaussianIntegers.pdf#page=9>

**[23]** Voight. Quaternion Algebras, section 25.2. Imaginary quadratic class number formula.  
<https://jvoight.github.io/quat-book.pdf#page=425>


## Sources · Number theory and the geometric correspondence

**[24]** Stanford number field notes. Cyclotomic fields and Galois action.  
<https://crypto.stanford.edu/pbc/notes/numberfield/cyclo.html>

**[25]** Bost and Connes. Hecke algebras, type III factors and phase transitions with spontaneous symmetry breaking in number theory.  
<https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/CONNES/1994-1998/M_95_38/M_95_38.pdf#page=2>

**[26]** Notes on regular, exact and additive categories. Effective quotients and kernel pairs.  
<https://sites.uclouvain.be/ctat2014/RegularCategories.pdf#page=7>

**[27]** McGill seminar notes. Modular Galois Representations. Quartic dihedral example, PDF p. 9.  
<https://www.math.mcgill.ca/goren/GS/MGR.pdf#page=9>

**[28]** Hatcher. Algebraic Topology, section 1.3. Unit quaternions and finite groups.  
<https://pi.math.cornell.edu/~hatcher/AT/AT-doublepage.pdf#page=42>

**[29]** Donaldson. Differential geometric treatment of the Narasimhan--Seshadri theorem.  
<https://www.math.auckland.ac.nz/~hekmati/Baraglia2017/Donaldson.pdf#page=1>

**[30]** Hitchin. The Self-Duality Equations on a Riemann Surface. Gauge and Higgs data.  
<https://pagine.dm.unipi.it/~a019210/Hitchin_Self-duality%20Equation%20on%20a%20Riemann%20surface.pdf#page=1>

**[31]** Kapustin and Witten. Electric-Magnetic Duality and the Geometric Langlands Program.  
<https://arxiv.org/abs/hep-th/0604151>

**[32]** Arinkin and Gaitsgory. Singular support of coherent sheaves, and the geometric Langlands conjecture.  
<https://arxiv.org/abs/1201.6343>

**[33]** Gaitsgory and Raskin. Proof of the geometric Langlands conjecture I. Construction of the functor.  
<https://arxiv.org/abs/2405.03599>

**[34]** Gaitsgory and Raskin. Proof of the geometric Langlands conjecture V. Multiplicity one.  
<https://arxiv.org/abs/2409.09856>

**[35]** Gaitsgory and Raskin. Geometric Langlands in positive characteristic from characteristic zero.  
<https://arxiv.org/abs/2508.02237>


## Sources · Recent work and further context

**[36]** OpenAI. The Restricted Geometric Langlands Equivalence in Positive Characteristic. September 2026 preprint, scope per abstract.  
<https://github.com/openai/math/tree/main/preprints/The-Restricted-Geometric-Langlands-Equivalence-in-Positive-Characteristic-September-24-2026>

**[37]** Ben-Zvi. What is the Geometric Langlands Correspondence about? Exposition.  
<https://arxiv.org/abs/2605.23167>

**[38]** Relationships between various characterisations of wave tails. Context for sharp propagation.  
<https://arxiv.org/abs/math-ph/0002026>

**[39]** Stanford Encyclopedia of Philosophy. Gauge Theories in Physics. Historical context for connections.  
<https://plato.stanford.edu/entries/gauge-theories/>

**[40]** Proof of the geometric Langlands conjecture II. Kac-Moody localization and the FLE.  
<https://arxiv.org/abs/2405.03648>

**[41]** Bristol lecture 26. Complex multiplication of elliptic curves. Background on integral endomorphisms.  
<https://people.maths.bris.ac.uk/~malab/PDFs/Algebraic%20Geometry%20L26.pdf#page=1>

**[42]** University of Passau. Algebra, chapter 6. Eighth roots of unity and field theory.  
<https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/Algebra.pdf#page=179>

**[43]** Sutherland. MIT 18.785, lecture 18. Dirichlet L-functions and periodic characters.  
<https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=6>

**[44]** Fast Computing Formulas for some Dirichlet L-Series. Related higher special values, not the proof at one.  
<https://arxiv.org/abs/2601.12495>

**[45]** Black hole horizons lecture notes. Null congruences and the expansion scalar. Background for the observer normalization.  
<https://imprs-lectures.aei.mpg.de/2022-computational-methods/wp-content/uploads/sites/6/2022/04/BH-Horizons.pdf#page=2>

**[46]** Hilbert. Mathematical Problems. Problem 6, Mathematical treatment of the axioms of physics.  
<https://www.gutenberg.org/files/71655/71655-h/71655-h.htm>

