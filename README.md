# High harmonics from mixed qubit clocks

Given n imperfect spins pointing in one unknown equatorial direction, how accurately can one produce a qubit whose phase advances m times as fast?

**A coherent converter beats every phase estimate followed by preparation when the requested harmonic grows as the square root of the number of input spins. Its exact limiting fidelity separates thermal damping from the spacing of the target levels.**

| Harmonic m divided by √n tends to c > 0 | Optimal fidelity above 1/2 |
| --- | --- |
| Coherent conversion | A folded Gaussian overlap times the polarization damping factor |
| Measure and prepare | exp(−c²/(2r²))/2 |
| Comparison at fixed 0 < r ≤ 1 | Strict coherent advantage for every finite positive c |

The input polarization r is fixed and known. The channel is deterministic, and the score is the worst-phase squared fidelity of one output qubit. The two-level target may equally be encoded by the all-zero and all-one strings on m spins.

## Reading routes

- [Scientific account](science/README.md) · [The spin sectors and the converter](science/converter.md) · [The sharp harmonic limit](science/harmonics.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The check projects two spins exactly and compares numerical folded overlaps with the estimation benchmark at three spacings.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
