# The sharp harmonic limit

[Science guide](README.md) · [Checks](../verification/README.md)

## Main formula

For fixed polarization 0 < r ≤ 1 and integers m/√n → c in (0,∞), set

> `g(x) = √(2/π) exp(−2x²),       G(x) = Σ over integers h of g(x+2hc),`  
> `D = exp(−(1−r²)c²/(2r²)).`

For the deterministic [conversion problem](converter.md), the optimal worst-phase squared fidelity tends to

> `1/2 + D ∫ from 0 to c of √(G(x)G(x+c)) dx.`

For measure and prepare the limiting value is 1/2 + exp(−c²/(2r²))/2. The former is strictly larger. The integral is at most 1/2 by the arithmetic-geometric mean inequality and normalization over a period.

## Conditional spin kernel

The measured spin has L/n → r in probability. Indeed Jₓ/n concentrates at r/2 by the product input at phase zero. Also the expectation of J²−Jₓ² is n/2 since the other two components have mean zero and variance n/4 each. J² and Jₓ commute, and the nonnegative gap j(j+1)−Jₓ² divided by n² tends to zero in probability. The spin law is independent of phase.

Take any deterministic sequence of such sectors L/n → r. Define z = (1−r)/(1+r) = exp(−2β), also valid at r = 1 by continuity. Let b(k) be the fair Binomial(L,1/2) probability. Let B(k,l) be the joint count probability in L independent pairs of fair bits whose correlation is z. A pair agrees with probability (1+z)/2 and either equal value is equally likely. In the symmetric excitation basis,

> `R(k,l) = [(1−z)/(1−z^(L+1))] B(k,l)/√(b(k)b(l)).`

Indeed exp(βX) divided by exp β is the stochastic transition matrix of one such pair. Summing product entries between normalized uniform excitation vectors gives B divided by the geometric mean. The trace on the symmetric space is 1+z+…+z^L from the eigenbasis of X. This recovers the normalization and also the pure limit.

With u = 2(k−L/2)/√L and v = 2(l−L/2)/√L, apply the lattice local central limit theorem to B and b, uniformly on bounded u,v. The pair distribution has full support and nonsingular covariance since z < 1. The joint Gaussian exponent is −(u²−2zuv+v²)/(2(1−z²)), and its prefactor is 4/(2πL√(1−z²)). The marginal prefactor is 2/√(2πL). Equivalently these estimates follow by Fourier inversion. Outside a neighborhood of zero in the principal frequency cell the characteristic modulus is uniformly below one. Inside, the quadratic Taylor expansion after scaling by √L is dominated by a Gaussian because the covariance is positive definite. Integration gives the indicated densities and uniform absolute error after scaling.

Put xₖ = (k−L/2)/√n. Substitution gives, uniformly on each bounded region,

> `R(k,k) = g(xₖ)/√n + o(1/√n),`  
> `R(k,l)/√(R(k,k)R(l,l)) = exp(−z(u−v)²/(2(1−z²))) + o(1).`

At l = k+m the second expression tends to D. The diagonal approximation is tight because the limiting density integrates to one and each R has trace one. By positivity the total weight of edges with either endpoint outside a growing central window is bounded by twice the square root of the diagonal tail, by Cauchy–Schwarz. Hence the entire edge family can be replaced in sum of absolute errors by D times the geometric means of pₖ = g(xₖ)/√n, with vanishing error. This works uniformly over the allocations aₖ in the finite optimization because all allocation multipliers lie in [0,1].

## Folding the paths

The Gaussian samples are log-concave. By the path identity, sum √(EO) over residues modulo m. For each residue select the unique site with xₖ in [0,m/√n), for all sufficiently large n. Use that site as even, which may exchange the two sums without changing the answer. The even sum times √n approaches the periodization G at that site, and the odd sum times √n approaches G shifted by c. The approximation is uniform because the spacing stays bounded away from zero, the Gaussian tails are summable uniformly and both physical endpoints diverge on this scale. The residue sum is a Riemann sum of the displayed integral.

For measurement followed by preparation, sum the adjacent geometric means directly with the factor 1/2. Completing the square gives ∫ √(g(x)g(x+c)) dx over the real line equal to exp(−c²/2). Multiplication by D gives the stated answer. To see strict separation, split this real-line integral into adjacent intervals of length c and group even and odd starting intervals separately. For each x in [0,c), either group is bounded by √(G(x)G(x+c)) by Cauchy–Schwarz over translates. The ratios of successive displaced Gaussian samples vary with the translate, so both inequalities are strict. D is positive.

All limits were established on every sequence with L/n → r. Since the conditional scores are bounded, concentration of L/n implies the same limits on averaging. The resulting advantage comes from coherently coupling neighboring charge classes. The calculation does not determine the finite-size correction at fixed m or cover a polarization vanishing with n.
