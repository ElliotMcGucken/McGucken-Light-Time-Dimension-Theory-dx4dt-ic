# Part XVII audit for The McGucken Sphere dx4/dt=ic, v21

The v20 body from section 1 to the end of Part XVI was matched byte for byte in v21. The cover version, abstract, contents ranges and contents size changed, and two references were appended. Part XVII is section 75, pages 153–162. This audit concerns the additions. The earlier proofs were not all independently rederived.

| Result | Assumptions and scope |
| --- | --- |
| 105–106 | Flat space, scalar retarded Green function, full integration in reception time and normalized Newtonian interaction. A signal linking two points exactly at their own expansion ages is more restrictive. |
| 107–108 | Probability surface measure, normalization by monopole self-energy, antipodal projection and the existing real-place subtraction. Every magnetic component is counted. The even trace diverges at zero separation. |
| 109 | Positive self-adjoint generator, analytic continuation and reflection positivity for the free operator. The stochastic interpretation uses Gaussian noise. No derivation of a thermodynamic entropy law from contraction alone. |
| 75.7–75.8 | The boundary solution in the monopole inversion was retained. The recurrence table and all 26 dualities distinguish identities from analogies. |
| 110 | The compact-history identity uses the explicit formula and absolute local convergence of the regularized zero sum. The all-width converse invokes the earlier equivalence only to describe the problem. |
| 111–112 | The localized 32-fold convolution annihilates one pole moment. The comparison uses the external Platt–Trudgian theorem through 3 times 10 to the 12, then a strip and counting bound. The multiplier at an unverified zero is squared without taking its modulus. |
| 113 | Zero-location-independent angular bound on pulse supports with one vanishing moment. This is an infinite-dimensional restricted sector. |
| 114 | The three fixed meshes are distinct. Each inequality covers every complex vector on the stated grid. The lower bound is in jump energy. A terminal cancellation is needed only to turn the vector into a compact cell history. |
| 115 | A continuum error is retained. No estimate here eliminates that error for all histories. Full-domain positivity at 11.066 and all widths is not proved. |

The companion program combines the earlier script, a 160-bit prime-power enumeration, and a second 224-bit check using the smallest prime factor of each integer and direct log n. Both computations used python-flint with assertions enabled. The counts, retained masses, and outward rounded bounds in both tables passed. Neither calculation constructs a dense matrix or verifies the external zero list. Run with Python 3 and python-flint without optimization.

Three pdfLaTeX passes produced 164 pages. Checked the first page and the new pages visually, verified section 1 on page 2, the contents entry on page 1, and embedded Latin Modern fonts. No unresolved references or overfull boxes were detected. Inherited underfull-box warnings remain. No independent peer review or priority claim is implied.
