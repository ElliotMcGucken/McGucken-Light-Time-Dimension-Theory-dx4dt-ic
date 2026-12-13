**MATHEMATICAL PHYSICS**

# The McGucken Principle $dx_4/dt = ic$ and the Physical Geometry of the Hopf Fibration

## How the Fourth Dimension Expanding at the Velocity of Light as a Spherically Symmetric McGucken Sphere Gives Rise to the Hopf Bundle of Null Directions and Spinor Phases

**Abstract.** The McGucken Principle describes a spherically symmetric advance of the fourth dimension at the speed of light from every spacetime event. Fix an event, an observer and a positive radius of its outgoing wavefront. We prove that the normalized two-spinor representatives of the wavefront form the Hopf circle bundle. The determinant of the Hermitian matrix representing a displacement vanishes on the wavefront. Its positive trace fixes the spinor norm, and its rank-one image fixes a complex line. All unit vectors in that line represent the same outgoing direction. We construct smooth local representatives and compute their transition function, whose winding has absolute value one. A second proof identifies the bundle with the spin double cover of the oriented transverse-frame bundle of the round sphere. We then compute the natural connection, its holonomy, the linking of two fibers, and the action of radial expansion. All constructions take place at a single event and extend to every emission event by the same argument.

**Theorem.** Write $B_{p,u}(R)$ for the observer’s cut of the future null cone at event $p$ and radius $R$. For every $R>0$ the space of unit spinor representatives over $B_{p,u}(R)$ is a smooth principal circle bundle isomorphic to

$$
S^1 \longrightarrow S^3 \xrightarrow{h} S^2.
$$

In unnormalized spinor coordinates the family over all positive radii is the product of this bundle with the positive radial half-line. Under the McGucken expansion $R=c(t-t_0)$, the spinor norm varies as $\sqrt{c(t-t_0)}$ and the normalized Hopf projection is independent of time.

The proof uses the oriented local Lorentz geometry of outgoing light and its two-spinor representation. The phase circle in the theorem is the set of all representatives of one direction. This definition specifies the physical and mathematical objects on both sides of the projection.

## 1. The physical wavefront and the observer’s cut

McGucken proposes that the fourth dimension expands at speed $c$, with $dx_4/dt=ic$, spherically from each event. In the programme the wavelength sets the action $h$ and the sphere’s volume enters the proposed account of nonlocality [1, 2]. The present theorem uses the propagation and rotational symmetry in this physical premise. The coordinate notation $x_4=ict$ encodes the time coordinate. For the calculation we use the real length coordinate $x^0=ct$ and Lorentz signature $(+,-,-,-)$.

Let $T_p$ be the four-dimensional tangent space at an event $p$, with inner product $g$. Fix a future-directed unit timelike vector $u$, so $g(u,u)=1$. It describes the observer’s time axis. On the three-dimensional rest space $u^\perp$ use the positive inner product $-g$. A future null displacement $k\ne 0$ satisfies $g(k,k)=0$. Its observer radius is $R=g(u,k)>0$. The vector $v=k-Ru$ obeys

$$
g(u,v)=0,\qquad g(v,v)=-R^2.
$$

Consequently $n=v/R$ is a unit spatial vector. Conversely each such $n$ gives the unique displacement $k=R(u+n)$ on this cut. These smooth inverse maps identify

$$
B_{p,u}(R)=\{k:g(k,k)=0,\ g(u,k)=R\}\quad\text{with}\quad S^2.
$$

Choose an oriented orthonormal spatial frame to write $u=(1,0)$ and $k=(R,Rn)$. In flat spacetime the corresponding wavefront at time $t$ consists of the actual endpoints $p+k$ with $R=c(t-t_0)$. In curved spacetime the construction at $p$ is exact on its tangent null cone. To obtain a wavefront in spacetime one can follow the associated null geodesics by the exponential map where this map is regular and one-to-one. Global focusing can affect the endpoint surface. The bundle over the initial directions at $p$ is defined independently of such focusing.

A principal circle bundle over a base $B$ means a smooth space $E$ with a projection onto $B$, a free phase action on $E$ transitive on each fiber, and smooth product coordinates $U\times S^1$ over neighborhoods $U$ of the base. The following sections verify all three properties.

## 2. Rank-one factorization and its complete ambiguity

Fix the spatial frame of §1. Associate to any real four-vector $k$ the Hermitian matrix

$$
K(k)=\frac12\begin{pmatrix}
k^0+k^3 & k^1-ik^2\\
k^1+ik^2 & k^0-k^3
\end{pmatrix}.
$$

The entries recover $k$: the trace gives $k^0$, the diagonal difference gives $k^3$, and twice the lower off-diagonal entry gives $k^1+ik^2$. Multiplication gives

$$
4\det K=(k^0)^2-(k^1)^2-(k^2)^2-(k^3)^2.
$$

Thus future null displacements correspond bijectively to nonzero positive Hermitian matrices of rank one. Indeed a Hermitian matrix with positive trace $R$ and zero determinant has eigenvalues $R$ and $0$.

**Lemma 1.** On $B_{p,u}(R)$, the matrix $P=K/R$ is the orthogonal projector onto a one-dimensional complex subspace. Its complete set of factorizations is

$$
P=zz^\dagger,\qquad z^\dagger z=1,\qquad z\sim e^{i\chi}z.
$$

Here $\dagger$ denotes conjugate transpose and $\chi$ is real modulo $2\pi$.

**Proof.** Pick a unit eigenvector $z$ for eigenvalue one of $P$. Both $P$ and $zz^\dagger$ act as the identity on the span of $z$ and vanish on its orthogonal complement. Conversely the image of $ww^\dagger$ for a unit $w$ is the span of $w$. Equality with $zz^\dagger$ requires $w=\lambda z$ and the norms require $|\lambda|=1$. Each such $\lambda$ indeed preserves the projector. This proves both necessity and sufficiency.

With $\xi=\sqrt R\,z$ the dimensional factorization is $K=\xi\xi^\dagger$ and $\xi^\dagger\xi=R$. Since $k$ is a displacement here, $\xi$ has units of square root of length. The same rank-one identity is often written for a photon four-momentum, in which case the normalization has different units. Only the direction and the normalized bundle enter the angular theorem.

The factorization also identifies the base with $\mathbb{CP}^1$, the set of complex lines in $\mathbb C^2$. A line determines its orthogonal projector uniquely. Conversely every such projector gives a point of the cut by the inverse matrix formula. The physical direction is thus recoverable from its complex line without choosing any particular vector on it.

## 3. The Hopf projection and its single winding

The normalized vectors $z=(z_1,z_2)$ obey $|z_1|^2+|z_2|^2=1$. In four real coordinates they form $S^3$. Equating $zz^\dagger$ with $K/R$ gives the projection

$$
h(z)=\big(2\operatorname{Re}(\bar z_1z_2),2\operatorname{Im}(\bar z_1z_2),|z_1|^2-|z_2|^2\big).
$$

Its squared norm is $(|z_1|^2+|z_2|^2)^2=1$. Lemma 1 proves that $h$ is onto and identifies its fibers with the orbits of the free action $z\mapsto ze^{i\chi}$.

**Lemma 2.** The projection has smooth local sections whose equatorial transition winds once.

**Proof.** Let $U_N$ omit the south pole and $U_S$ omit the north pole. On these charts define

$$
s_N(n)=\frac{(1+n_3,n_1+in_2)^T}{\sqrt{2(1+n_3)}},\qquad
s_S(n)=\frac{(n_1-in_2,1-n_3)^T}{\sqrt{2(1-n_3)}}.
$$

The formulas are smooth even at the included poles. Direct substitution gives norm one and $h(s_j(n))=n$. Product coordinates on either chart send $(n,\lambda)$ to $\lambda s_j(n)$, with inverse $z\mapsto(h(z),s_j(h(z))^\dagger z)$. On the overlap use $n_1+in_2=\sin\theta\,e^{i\phi}$. Cancellation gives

$$
s_S=e^{-i\phi}s_N.
$$

For a positively oriented traverse in increasing $\phi$, this transition has winding $-1$. Changing either local section multiplies it by a phase function extending over the corresponding closed hemisphere. The boundary loop of such a function shrinks to a constant through concentric circles in the disk and therefore has winding zero. The absolute winding of the transition remains one. A global section would trivialize both hemispheres with identical boundary values and winding zero, an impossibility.

**Conclusion of the first proof.** The projection just constructed is the complex Hopf map [3]. The explicit inverse charts prove it is a smooth principal bundle. The winding calculation exhibits its nontrivial topology. Every step started at a point of the physical direction sphere or at a representative of that point. At the north pole the fiber is $(e^{i\chi},0)$, and at the south pole it is $(0,e^{i\chi})$. Those two circles already display how different points on the physical sky have disjoint families of representatives.

## 4. A second construction from the rotations of the sphere

There is an intrinsic route starting with the oriented round direction sphere. A rotation $A\in SO(3)$ carries a reference north direction $e_3$ to $Ae_3$. Specifying $Ae_1$ then fixes a unit transverse vector, and $Ae_2=(Ae_3)\times(Ae_1)$ completes the frame. The projection $A\mapsto Ae_3$ is therefore the oriented transverse-frame bundle. Its stabilizer at $e_3$ is the circle of rotations about that axis.

To lift rotations, use unit quaternions $q=a+b\mathbf i+c\mathbf j+d\mathbf k$, where $\mathbf i^2=\mathbf j^2=\mathbf k^2=\mathbf i\mathbf j\mathbf k=-1$. Identify imaginary quaternions with oriented spatial vectors. Conjugation $\rho(q)v=qvq^{-1}$ preserves their inner product and orientation. Indeed quaternion norm is multiplicative, and the unit quaternions form the connected sphere $S^3$. For a unit imaginary axis $v$, multiplication shows that $q=\cos(\alpha/2)+v\sin(\alpha/2)$ fixes $v$ and rotates its orthogonal plane through $\alpha$.

Every proper rotation has a fixed unit axis: its nonreal eigenvalues occur in conjugate pairs and its determinant is one. Its action on the perpendicular plane is a planar rotation. Thus $\rho$ is onto. A quaternion in its kernel commutes with $\mathbf i,\mathbf j,\mathbf k$ and hence is a real unit, $+1$ or $-1$. The half-angle formula gives smooth local lifts near the identity and their translates near every rotation. This is the spin double cover.

Now fix the reference axis $\mathbf i$ and project $q$ to $q\mathbf i q^{-1}$. The fiber over $\mathbf i$ consists exactly of the units commuting with $\mathbf i$, namely $e^{\mathbf i\chi}$. The fiber over $q\mathbf i q^{-1}$ is therefore $qe^{\mathbf i\chi}$. This realizes the homogeneous space $S^3/S^1=S^2$. To identify the map with §3, write $q=\bar z_1+\mathbf j\bar z_2$ with $z_1,z_2$ complex in the $1,\mathbf i$ plane. Right multiplication by $e^{-\mathbf i\chi}$ multiplies both $z_1,z_2$ by that phase. More explicitly the rotation $q\mathbf i q^{-1}$ equals

$$
(|z_1|^2-|z_2|^2)\mathbf i+2\operatorname{Im}(\bar z_1z_2)\mathbf j-2\operatorname{Re}(\bar z_1z_2)\mathbf k.
$$

Thus the coordinates in the oriented frame $(-\mathbf k,\mathbf j,\mathbf i)$ reproduce $h(z)$ term by term. This proves the same theorem directly from rotations and their spin lift.

In the quaternion convention above a spinor phase change through $\chi$ rotates the transverse frame about its axis through $-2\chi$. A full $2\pi$ rotation of the frame sends its chosen lift to its negative. The spin transition of winding $-1$ therefore induces a frame transition of absolute winding two. This is why attaching a transverse frame to each direction and attaching a normalized spin representative yield different total spaces, $SO(3)$ and $S^3$ respectively. Both project to the same physical sky.

## 5. Connection, solid angle, and linking

The round metric on the unit spinors defines horizontal transport. At $z$, the phase tangent is $iz$. For a tangent displacement $dz$, differentiating $z^\dagger z=1$ shows that $z^\dagger dz$ is purely imaginary. Hence the real one-form

$$
\alpha=-iz^\dagger dz
$$

takes value one on $iz$. Its kernel is precisely the round-metric orthogonal complement of the fiber tangent, since the real inner product with $iz$ is $\operatorname{Re}(-iz^\dagger dz)$. Under a variable phase $z\mapsto e^{i\chi}z$ the form becomes $\alpha+d\chi$.

On the north chart write $s_N=(\cos(\theta/2),e^{i\phi}\sin(\theta/2))^T$. Its pullback of $\alpha$ and the south pullback satisfy

$$
A_N=\tfrac12(1-\cos\theta)d\phi,\qquad A_S=A_N-d\phi.
$$

They have the same exterior derivative,

$$
F=\tfrac12\sin\theta\,d\theta\wedge d\phi,\qquad
\frac{1}{2\pi}\int_{S^2}F=1.
$$

These signs use the phase action and the orientation $d\theta\wedge d\phi$ in the interior of the spherical chart. Using the inverse transition exchanges the sign of its winding. The flux computation and the transition calculation agree because the two oriented hemisphere boundaries traverse the equator oppositely.

For a horizontal lift $z=e^{i\chi}s_N(n)$ one has $d\chi=-A_N$. Stokes’ theorem therefore gives phase $\exp(-i\Omega/2)$ around a contractible chart loop bounding oriented solid angle $\Omega$. For a loop crossing charts subdivide a spanning surface and use the transition on internal boundaries. Internal contributions cancel modulo $2\pi$. Two spanning surfaces change $\Omega$ by an integer multiple of $4\pi$, leaving the phase unchanged. This statement concerns transport along a loop of directions. Direct outward propagation at fixed direction has constant normalized spinor as a possible lift.

The two pole fibers in §3 also give an explicit linking computation. Write $z_2=x+iy$. The subset $y=0$, $x\ge 0$ in $S^3$ is a hemisphere of the two-sphere $|z_1|^2+x^2=1$. Its boundary is the north fiber $z_2=0$. The south fiber meets its interior once, at $(z_1,z_2)=(0,1)$, transversely since its tangent there points in the $y$ direction. By the oriented intersection definition of linking, the absolute linking number is one. Every other ordered pair of distinct directions can be moved continuously to this pole pair while keeping the directions distinct: move the first by a rotation, then move the second in the complement of the first. The lifted circles stay disjoint during the motion, preserving their linking number.

## 6. Expansion, covariance, and the event at the apex

**Proposition.** Over the punctured future cone the spinor bundle is the radial product of the Hopf bundle. With a chosen unit of length the diffeomorphism and inverse are

$$
(R,z)\longmapsto \xi=\sqrt R\,z,\qquad
\xi\longmapsto\left(\xi^\dagger\xi,\frac{\xi}{\sqrt{\xi^\dagger\xi}}\right).
$$

Indeed the first map has image $\mathbb C^2\setminus\{0\}$, and direct substitution gives both inverse identities. In these coordinates the projection sends $(R,z)$ to $(R,h(z))$. Advancing from $R_1$ to $R_2$ acts by $\xi\mapsto\sqrt{R_2/R_1}\,\xi$. This map commutes with the circle action and covers $k\mapsto(R_2/R_1)k$ on displacements. Thus it preserves the entire bundle, including the angular connection and transition. The speed $c$ enters when this family is parameterized by the observer’s elapsed time. The angular bundle at one radius uses only the direction sphere and its spin geometry.

At $R=0$ the unnormalized spinor equals zero. Multiplication by any phase fixes this point, and a propagation direction cannot be extracted there by dividing by $R$. Geometrically, each event supplies an apex from which all future directions can emanate. For any prescribed positive radius the construction over that event’s sky works in full. This describes precisely how the circle bundle belongs to the emerging fronts.

**Change of spin frame.** Let $L$ be a complex two-by-two matrix with determinant one. Then $K\mapsto LKL^\dagger$ is real-linear on Hermitian matrices, preserves the Lorentz quadratic form by the determinant identity, and preserves future null positivity. If $K=Rzz^\dagger$ with $|z|=1$, the transformed cut variables are

$$
R'=R\lVert Lz\rVert^2,\qquad z'=Lz/\lVert Lz\rVert.
$$

Both the scale and the transformed line are independent of the choice of the original phase. The map on normalized vectors commutes with phase multiplication and has inverse obtained from $L^{-1}$. For a unitary $L$ the radius remains fixed. For a boost the transformed radius can depend on direction. Thus a choice of observer specifies a cut, while the projection to projective future-null directions is compatible with spin-frame changes even across different cuts.

**Conclusion.** McGucken’s expanding wavefront supplies the sky of outgoing displacements at each event. A direction on that sky fixes a complex spin line. The unit vectors on all those lines form $S^3$, and the projection back to directions has transition of absolute winding one. The frame construction identifies the same circle as the lifted rotations about a ray. Expansion carries the resulting Hopf bundle through every positive radius by a scalar dilation. This proves the stated theorem.

## Sources and conventions

[1] Elliot McGucken, *The McGucken Principle $dx_4/dt=ic$ Reading of the Hopf Fibration and Twistor Space. The Expanding Fourth Dimension as Physical Mechanism.* The programme’s connection between the expanding null sphere and spinor geometry motivates the question studied here. McGucken physics manuscript repository, also for [2].

<https://github.com/ElliotMcGucken/McGucken-Light-Time-Dimension-Theory-dx4dt-ic>

[2] Elliot McGucken, *Quantum Mechanics Derived from the McGucken Principle. A Complete Derivation as a Chain of Theorems*, manuscript dated 11 December 2026, supplied v9 edition. The opening statement gives the physical premise used in §1. Theorem 40.13 treats the related projective-spinor and twistor incidence construction. The proofs here use the single-event direction sphere.

[3] David W. Lyons, “An Elementary Introduction to the Hopf Fibration,” *Mathematics Magazine* **76** (2003), 87–98. Classical background on the Hopf map, quaternions and the geometry of its fibers.

<https://doi.org/10.1080/0025570X.2003.11953158>

**Notation.** $S^m$ is the unit sphere of real dimension $m$. The symbols $S^2$ and $S^3$ refer respectively to the observer’s unit directions and to the normalized spin representatives. Multiplying a unit direction by $R$ restores the physical radius of the front. The complex structure $i$ in the two-spinor space enters its representation of oriented Lorentz geometry. The coordinate convention $x_4=ict$ in the statement of the physical principle fixes a time-coordinate notation. All factors of $c$ and all signs of the transition and holonomy in the calculations above follow the indicated coordinate and phase conventions.
