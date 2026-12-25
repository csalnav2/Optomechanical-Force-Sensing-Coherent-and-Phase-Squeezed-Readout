# A Quantum Billiard–Inspired Optomechanical Resonator
### Coherent and phase-squeezed optical force sensing

**Research direction:** Christopher Salnave, developed with OpenAI Dot.  
**Release:** v0.1.1 collaboration preview (December 20, 2026); documentation updated December 25, 2026, to summarize subsequent simulations.

This project explores how moving boundaries reshape quantum wave dynamics and how related boundary deformation could motivate an optomechanical resonator for precision force sensing. The proposed device compares coherent laser light with phase-squeezed light, asking when a reduction in optical phase noise outweighs increased radiation-pressure backaction.

**Research question:** Under phase-quadrature squeezing and matched optical-power conditions, how does the incoming spatial mode affect readout noise, radiation-pressure backaction, and resulting force sensitivity?

## From quantum billiards to a ring

The billiard stage compares hard and finite barriers in cube, sphere, stadium and limaçon geometries, including moving boundaries. Its Wigner animations visualize the reduced one-coordinate phase-space distribution of a simulated quantum wavepacket. They are not electromagnetic field maps or complete six-dimensional Wigner functions.

The optical stage investigates the related geometry question with an illustrative ring, nearby bus waveguide, and mechanical breathing/translation. A deforming dielectric boundary can shift optical resonances or alter coupling. The link is a shared wave-boundary principle; quantum-particle confinement is not the same as optical confinement. The later geometry-derived optical calculations provide numerical comparisons, but do not establish a calibrated physical force sensor.

## Mathematical background

A moving optical boundary shifts the resonance, so in the linear approximation:

$$
\omega_c(x)\simeq\omega_c(0)+Gx,\qquad
F_{\mathrm{opt}}=-\hbar G\langle n\rangle.
$$

Here $G=\partial\omega_c/\partial x$ is the dispersive coupling, $x$ is displacement, and $n$ is photon number. Phase-quadrature squeezing redistributes uncertainty: for coherent vacuum variance $1/2$ and squeezing strength $r$,

$$
\mathrm{Var}(Y)=\tfrac12e^{-2r},\qquad
\mathrm{Var}(X)=\tfrac12e^{2r}.
$$

Reducing readout noise can improve estimation precision, but increased amplitude fluctuations can drive radiation-pressure backaction. For a normalized force $q=F/F_0$ (with reference force $F_0$) and measurement outcome $y$, classical Fisher information is

$$
F_C(q)=\mathbb E\left[\left(\frac{\partial\ln p(y\mid q)}{\partial q}\right)^2\right]\le F_Q(q).
$$

For a locally unbiased estimator with $\nu$ independent observations, the Cramér–Rao bound is

$$
\mathrm{Var}(\hat q)\ge\frac{1}{\nu F_C(q)}\ge\frac{1}{\nu F_Q(q)}.
$$

See [MATH.md](MATH.md) for selected derivations and assumptions. The implementation and calibration details are intentionally excluded.

## Selected simulation results

In an illustrative normalized time-domain force control, resonant light produced a mean modeled displacement of 0.06897 versus 0.00422 when detuned; disabling optical force gave zero modeled displacement despite stored light. No units of nanometers or Newtons are implied.

The separate force-readout model held the force, input photon budget (including squeezing photons), bandwidth and averaging fixed within each regime. It included optical loss and assumed aligned phase or amplitude quadrature, independent imprecision, backaction and thermal contributions.

| Modeled noise regime | Phase-squeezed RMS error vs coherent | Amplitude-squeezed RMS error vs coherent |
|---|---:|---:|
| Readout-limited | −16.2% | +64.6% |
| Thermal-limited | −2.4% | +12.7% |
| Radiation-pressure-backaction-limited | +70.0% | −12.8% |
| Lossy readout | −4.7% | +23.6% |

Negative is better. The model suggests phase squeezing may help when imprecision dominates, but not when amplitude-noise-driven backaction dominates. It does **not** demonstrate a physical quantum sensor, absolute sensitivity, improved force exertion, a limit-beating result or quantized mechanical motion. The model compares matched coherent references, not the optimum of every classical strategy.

### Subsequent transverse-mode and Fisher-information comparison (December 24)

A separate normalized Gaussian readout simulation compared coherent and phase-squeezed probes (25 mean input photons and 80% detection efficiency in the displayed model). The three spatial modes were assigned different effective couplings: TEM00 = 1.0, HG10 = 1.3 and LG01 = 0.8. The values below are dimensionless Fisher information for the normalized force, not calibrated sensitivity in N/√Hz.

| Spatial mode | CFI coherent → squeezed | QFI coherent → squeezed |
|---|---:|---:|
| TEM00 | 1.278 → 2.076 (+62.4%) | 1.288 → 2.155 (+67.3%) |
| HG10 | 1.880 → 2.721 (+44.7%) | 1.915 → 2.962 (+54.7%) |
| LG01 | 0.884 → 1.537 (+73.9%) | 0.887 → 1.565 (+76.4%) |

HG10 gives the highest absolute information in this assigned-coupling comparison, while LG01 gives the greatest relative gain from squeezing. At equal effective coupling, the model gives identical mode results. This is not a universal HG advantage. The HG10 classical information gain corresponds to a reduction of approximately 16.9% in the local standard-deviation bound, not an experimentally measured error reduction.

In subsequent simplified overlap and backaction comparisons, HG/LG profiles reduced modeled RMS error by 12.1% relative to a Gaussian profile when the mechanical overlap was center-weighted, but increased it by 23.2% when it was annular. Those are conditional model results; the mode ranking depends on the mechanical geometry and noise budget. SPSA wavefront modulation has not yet established a robust intrinsic force-sensing advantage under matched resources. Absolute force calibration and a fully validated combined spatial-mode, squeezing, and mechanical-backaction model remain open.

These later comparisons are separate from the original twelve-row preview. The public preview script checks its archived force-noise values, not the newer information calculations or the full private solver.

## Preview code and collaboration

To reproduce the archived public numerical check, execute:

```sh
python preview.py my_results.json
```

The standalone Python code contains the selected normalized data and independently checks the selected normalized force-noise rows and recalculates their RMS ratios; it does not reproduce the full optical dynamics or regenerate the original simulated noise variance. No external libraries, API keys or cloud services are needed. See [CONTRIBUTING.md](CONTRIBUTING.md) for a reproducible experiment format.

## Media

The original public repository contains the preview footage and force-readout comparison. For example, see [Force_Readout_Comparison_Small.mp4](Force_Readout_Comparison_Small.mp4).

- Quantum_Billiards_Box_Wigner_Small.mp4: archived hard-wall box replay with three reduced Wigner marginals.
- Quantum_Billiards_Wigner_Small.mp4: archived moving finite-wall replay, comparing a joint section and x-reduced Wigner marginal.
- Billiards_Centered_Breathing_Small.mp4 and Billiards_Rigid_Translation_Small.mp4: schematic deformation and translation cases.
- Billiards_3D_Orbit_Small.mp4: interactive-layout orbit recorded as an MP4.

The Wigner footage represents the earlier archived wave simulations, not a recording of the latest dashboard. The ring movies are illustrative visualizations, not physical measurements or evidence of squeezed-light force sensing. The quantitative force-readout comparison is supplied separately in the preview code and as Force_Readout_Comparison_Small.mp4 (presentation reveal of static results, not new dynamics).

## References

1. M. Aspelmeyer, T. J. Kippenberg, F. Marquardt, [Cavity optomechanics](https://doi.org/10.1103/RevModPhys.86.1391), Reviews of Modern Physics 86, 1391 (2014). Background for dispersive coupling, mechanics and radiation-pressure noise.
2. L. Kleybolte, P. Gewecke, A. Sawadsky, M. Korobko, R. Schnabel, [Squeezed-Light Interferometry on a Cryogenically Cooled Micromechanical Membrane](https://doi.org/10.1103/PhysRevLett.125.213601), Physical Review Letters 125, 213601 (2020). Independent experimental precedent for squeezed-light displacement readout; not a validation of this ring model.

3. S. L. Braunstein and C. M. Caves, [Statistical distance and the geometry of quantum states](https://doi.org/10.1103/PhysRevLett.72.3439), Physical Review Letters 72, 3439 (1994).
4. J. B. Clark et al., [Observation of strong radiation pressure forces from squeezed light on a mechanical oscillator](https://doi.org/10.1038/nphys3701), Nature Physics 12, 683–687 (2016).
5. L. Allen et al., [Orbital angular momentum of light and the transformation of Laguerre-Gaussian laser modes](https://doi.org/10.1103/PhysRevA.45.8185), Physical Review A 45, 8185 (1992).

6. S. G. Johnson et al., [Perturbation theory for Maxwell’s equations with shifting material boundaries](https://doi.org/10.1103/PhysRevE.65.066611), Physical Review E 65, 066611 (2002).
7. J. Wiersig and M. Hentschel, [Combining Directional Light Output and Ultralow Loss in Deformed Microdisks](https://doi.org/10.1103/PhysRevLett.100.033901), Physical Review Letters 100, 033901 (2008).

## Publication scope

This repository is a selective public preview. The included code is distributed under [Apache-2.0](LICENSE). The full dashboard, solver, private parameters, and internal parameter search are not included. Execution timestamps and checksums establish a traceable artifact, not an independent claim of priority or intellectual-property ownership.

This package is a selective public-preview draft, with Apache-2.0 licensing intended for the included code. It contains no private service credentials, full dashboard or hidden solver. Review before making the repository public. Execution timestamps and checksums establish a traceable artifact, not an independent claim of priority or intellectual-property ownership.
