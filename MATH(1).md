# Selected mathematical derivations

Christopher Salnave, with OpenAI Dot. Public preview prepared 2026-12-20T23:46:10+00:00 (UTC).

This note discloses standard physical relationships, not private implementation, device parameters, or optimization methods.

## 1. Moving quantum boundaries

The wavepacket evolves under a moving potential:

$$
i\hbar\frac{\partial\psi}{\partial t}=\left[-\frac{\hbar^2}{2m}\nabla^2+V(\mathbf r,t)\right]\psi.
$$

An impenetrable quantum wall imposes a vanishing wavefunction at its boundary; a finite wall permits penetration or transmission. The one-coordinate Wigner marginal is obtained from the reduced density matrix:

$$
W(x,p_x)=\frac{1}{2\pi\hbar}\int d\xi\,e^{-ip_x\xi/\hbar}\,\rho_x(x+\xi/2,x-\xi/2).
$$

## 2. Dispersive optical interaction

For the optical analogue, expand the resonance frequency around a mechanical equilibrium displacement:

$$
\omega_c(x)\simeq\omega_c(0)+Gx,\qquad G=\frac{\partial\omega_c}{\partial x}.
$$

For an optical mode with photon number $n$, the dispersive interaction energy is $\hbar\omega_c(x)n$. Differentiating with respect to displacement yields the mean force:

$$
F_{\mathrm{opt}}=-\hbar G\langle n\rangle.
$$

For small mechanical displacements in a linear mode,

$$
x(\Omega)=\chi_m(\Omega)F(\Omega),\qquad
\chi_m(\Omega)=\frac{1}{m_{\mathrm{eff}}(\Omega_m^2-\Omega^2-i\Gamma_m\Omega)}.
$$

A phase-sensitive optical readout converts the optical-frequency shift to a measured phase change, $\delta\phi\simeq (\partial\phi/\partial\omega_c)Gx$. Thus improving the phase measurement may improve force inference.

## 3. Quantum-noise tradeoff

Take normalized field quadratures $[X,Y]=i$, where coherent vacuum variance is $1/2$ in each. Ideal phase-quadrature squeezing with strength $r$ gives

$$
\mathrm{Var}(Y)=\tfrac12 e^{-2r},\quad
\mathrm{Var}(X)=\tfrac12 e^{2r},\quad
\mathrm{Var}(X)\mathrm{Var}(Y)=\tfrac14.
$$

Noise is redistributed, not removed altogether. Reduced phase variance can lower imprecision; extra amplitude fluctuations can raise fluctuating optical force. In a narrowband, uncorrelated linearized illustration, the force-referred noise budget is

$$
S_{FF}^{\rm total}=
S_{FF}^{\rm thermal}+S_{FF}^{\rm BA}+
\frac{S_{xx}^{\rm imp}}{|\chi_m|^2}.
$$

This omits possible cross-correlations. In the project preview, the noise contributions are integrated variances in a matched analysis band; the relative RMS force-estimation uncertainty is the square root of their sum normalized to the coherent baseline. These equations are standard physics; the public preview intentionally omits the full project solver, internal parameter search and device-geometry implementation.

## 4. Proposed spatial-mode control

The transverse input field may be written as a normalized mode profile $u_\mu(\mathbf r_\perp)$ multiplied by its optical mode amplitude. As a generic overlap principle, coupling into a guided mode $v$ involves a normalized field overlap. A scalar idealization is

$$
\eta_\mu=\left|\int_A v^*(\mathbf r_\perp)u_\mu(\mathbf r_\perp)\,dA\right|^2.
$$

The full vector electromagnetic overlap depends on the device, normalization and polarization. The mode profile is distinct from the field's quadrature statistics. Compare Gaussian, Hermite–Gaussian and Laguerre–Gaussian probes first at equal incident power and squeezing, then at matched circulating mode power and in-cavity covariance. No spatial-mode advantage has yet been simulated for this device.

## 5. Public numerical check

The archived illustrative force-referred variance budget was normalized to the coherent variance in each regime. With normalized contributions $i,b,t$ representing imprecision, backaction and thermal noise, the relative RMS is $\sqrt{i+b+t}$. The preview rechecks the 12 stored summaries, not the private field/transport solver. A decrease in RMS uncertainty is not proof of beating the standard quantum limit.

## References

- Aspelmeyer, Kippenberg, Marquardt, *Cavity optomechanics*, Rev. Mod. Phys. 86, 1391 (2014). https://doi.org/10.1103/RevModPhys.86.1391
- Kleybolte et al., *Squeezed-Light Interferometry on a Cryogenically Cooled Micromechanical Membrane*, Phys. Rev. Lett. 125, 213601 (2020). https://doi.org/10.1103/PhysRevLett.125.213601

These are independent foundations, not validation of this design.
