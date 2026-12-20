# Quantum Billiards to Optomechanical Force Sensing
### Coherent and phase-squeezed optical readout

**Research direction:** Christopher Salnave, developed with OpenAI Dot.  
**Release:** v0.1.1 collaboration preview (December 20, 2026; exact UTC export in PROVENANCE.json).

This project explores how moving boundaries reshape quantum wave dynamics and how related boundary deformation could motivate an optomechanical resonator for precision force sensing. The proposed device compares coherent laser light with phase-squeezed light, asking when a reduction in optical phase noise outweighs increased radiation-pressure backaction.

**Research question:** Under phase-quadrature squeezing and matched optical-power conditions, how does the incoming spatial mode affect readout noise, radiation-pressure backaction, and resulting force sensitivity?

## From quantum billiards to a ring

The billiard stage compares hard and finite barriers in cube, sphere, stadium and limaçon geometries, including moving boundaries. Its Wigner animations visualize the reduced one-coordinate phase-space distribution of a simulated quantum wavepacket. They are not electromagnetic field maps or complete six-dimensional Wigner functions.

The optical stage investigates the related geometry question with an illustrative ring, nearby bus waveguide, and mechanical breathing/translation. A deforming dielectric boundary can shift optical resonances or alter coupling. The link is a shared wave-boundary principle; quantum-particle confinement is not the same as optical confinement. A device-specific Maxwell calculation of mode frequencies and leakage is a necessary next step.

## Mathematical background

See [MATH.md](MATH.md) for selected derivations from moving quantum boundaries through dispersive optical force, quadrature squeezing, and force-referred readout noise.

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

The proposed spatial-mode comparison (Gaussian, Hermite–Gaussian, Laguerre–Gaussian) is a future test, not one already performed on the ring. First compare matched incident power, then match circulating power, in-cavity noise spectrum and guided mode. Otherwise different couplings confound the interpretation.

## Preview code and collaboration

Run the standalone notebook in Colab, or execute:

```sh
python preview.py my_results.json
```

The standalone Python code contains the selected normalized data and independently checks the selected normalized force-noise rows and recalculates their RMS ratios; it does not reproduce the full optical dynamics or regenerate the original simulated noise variance. No external libraries, API keys or cloud services are needed. See [CONTRIBUTING.md](CONTRIBUTING.md) for a reproducible experiment format.

## Media

Place the separately supplied MP4 files in a media/ directory if desired.

- Quantum_Billiards_Box_Wigner_Small.mp4: archived hard-wall box replay with three reduced Wigner marginals.
- Quantum_Billiards_Wigner_Small.mp4: archived moving finite-wall replay, comparing a joint section and x-reduced Wigner marginal.
- Billiards_Centered_Breathing_Small.mp4 and Billiards_Rigid_Translation_Small.mp4: schematic deformation and translation cases.
- Billiards_3D_Orbit_Small.mp4: interactive-layout orbit recorded as an MP4.

The Wigner footage represents the earlier archived wave simulations, not a recording of the latest dashboard. The ring movies are illustrative visualizations, not physical measurements or evidence of squeezed-light force sensing. The quantitative force-readout comparison is supplied separately in the preview code and as Force_Readout_Comparison_Small.mp4 (presentation reveal of static results, not new dynamics).

## References

1. M. Aspelmeyer, T. J. Kippenberg, F. Marquardt, [Cavity optomechanics](https://doi.org/10.1103/RevModPhys.86.1391), Reviews of Modern Physics 86, 1391 (2014). Background for dispersive coupling, mechanics and radiation-pressure noise.
2. L. Kleybolte, P. Gewecke, A. Sawadsky, M. Korobko, R. Schnabel, [Squeezed-Light Interferometry on a Cryogenically Cooled Micromechanical Membrane](https://doi.org/10.1103/PhysRevLett.125.213601), Physical Review Letters 125, 213601 (2020). Independent experimental precedent for squeezed-light displacement readout; not a validation of this ring model.

## Publication scope

This package is a selective public-preview draft, with Apache-2.0 licensing intended for the included code. It contains no private service credentials, full dashboard or hidden solver. Review before making the repository public. Execution timestamps and checksums establish a traceable artifact, not an independent claim of priority or intellectual-property ownership.
