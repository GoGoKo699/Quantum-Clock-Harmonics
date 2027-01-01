# The spin sectors and the converter

[Science guide](README.md) · [Next](harmonics.md)

## Task and reduction

The input is n copies of the qubit with diagonal entries 1/2 and lower off-diagonal entry r exp(iφ)/2, where 0 < r ≤ 1. The target has equal amplitudes 1/√2 and exp(imφ)/√2 for a positive integer m. Optimize the minimum over φ of squared fidelity with this pure target, over trace-preserving quantum channels. The same score applies to an m-spin cat target because outputs outside its two-dimensional span can be replaced by a fixed state in that span. Uniform phase averaging of the channel with opposite shifts at input and output turns its mean score into a constant. Thus the optimum equals the average optimum and can be attained covariantly.

At phase zero write β = arctanh r for r < 1. The state is proportional to exp(2β Jₓ) where Jₓ is total spin along x. The usual angular momentum decomposition into spin-j irreducible spaces and their multiplicities is block diagonal for every φ. Multiplicity registers are maximally mixed and independent conditional on j. Measure j without disturbing the input, discard that register of multiplicities and optimize in each spin space. A general channel restricted to the block with this fixed multiplicity state is itself a channel, so the reduction also bounds the optimum from above. At r = 1 only j = n/2 appears.

Write L = 2j. The spin space is the symmetric space of L qubits, with excitation index k = 0,…,L. A phase shift contributes exp(ikφ) up to a global factor. Let R be its conditional phase-zero density matrix. Its entries are real and nonnegative, by taking the product exponential in a symmetric basis with positive coefficients.

## A constructive optimization

Let aₖ be the probability of output zero on input basis state k. Phase averaging keeps only matrix elements separated by m. For a channel with Kraus matrices B, a contributing coefficient is the inner product of the column of amplitudes B(0,k) over the Kraus labels with the column B(1,k+m). Its modulus is at most √(aₖ(1−aₖ₊ₘ)). Thus the best conditional fidelity is

> `1/2 + max over 0 ≤ aₖ ≤ 1 of`  
> `      Σ from k = 0 to L−m of R(k,k+m) √(aₖ(1−aₖ₊ₘ)).`

For every k use one Kraus operator mapping k to zero with amplitude √aₖ and k+m to one with amplitude √(1−aₖ₊ₘ). Include labels k from −m through L, omitting terms outside the input space. Orthogonality of the two outputs makes the sum of the adjoint products identity. Each operator shifts charge by a fixed amount, hence the channel is covariant. All bounds are attained simultaneously. This is also an algorithm for any finite n using a concave objective on a box.

Measure-and-prepare channels have instead optimal excess equal to half the sum of R(k,k+m). For each measurement outcome the prepared output has coherence at most 1/2. Each effect has off-diagonal magnitude bounded by the geometric mean of its diagonal entries. Summing this bound over outcomes by Cauchy–Schwarz gives at most one per edge. Equality follows by the canonical phase measurement with density given by the outer product of the unnormalized vector with components exp(ikθ), against dθ/(2π), followed by preparation at phase mθ. This argument allows arbitrary estimates, outcomes and prepared states.

## An exact path identity for a Gaussian profile

Suppose first that R(k,k+m) is √(pₖ pₖ₊ₘ) for log-concave positive weights on a finite integer interval. Normalization is unnecessary. Split sites into paths of step m. Let E and O be the sums over even and odd positions in each path. The maximum contribution from one path is √(EO). Indeed each edge uses one portion aₖ pₖ of its left node and one portion (1−aₖ₊ₘ)pₖ₊ₘ of its right node. Cauchy–Schwarz gives the bound from the total portions on either parity.

If both parities occur, normalize their two laws by E and O. They admit a coupling along neighboring edges. To prove it, number positions from zero. For even index I with masses proportional to p at positions 2i and odd index J with masses proportional to p at 2i+1, log-concavity makes the odd-to-even mass ratio decreasing in i. Thus J is stochastically no larger than I, since a decreasing likelihood ratio crosses one at most once. Comparing masses at 2i and 2i−1 gives I stochastically no larger than J+1 by the same argument, including a possibly missing boundary atom by extending with zeros. Common quantiles therefore give J ≤ I ≤ J+1. These are exactly the adjacent pairs. Split the even masses and odd masses according to this coupling, multiplying by E and O respectively. All edge portions are now proportional, giving equality. A singleton path has zero contribution.

The [large-spin calculation](harmonics.md) shows that one common damping factor multiplies these path weights in the central region, even for mixed spins.
