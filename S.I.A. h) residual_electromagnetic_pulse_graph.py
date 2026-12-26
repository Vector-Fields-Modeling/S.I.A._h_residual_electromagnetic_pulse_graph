import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# PHYSICAL PARAMETERS (Underdamped RLC circuit: R=10 Ohm, L=2 uH, C=100 pF)
# =============================================================================
E_peak_target = 5.0e11       # V/m -> Critical design peak electric field
alpha = 2.5e6                # s^-1 -> Attenuation constant (R / 2L)
omega_d = 7.0666e7           # rad/s -> Underdamped angular frequency (11.25 MHz)

# Exact peak time and pre-exponential scale factor E0 so max(E) = 5.0e11 V/m
t_peak = np.arctan(omega_d / alpha) / omega_d   # ~21.73 ns
E0 = E_peak_target / (np.exp(-alpha * t_peak) * np.sin(omega_d * t_peak))  # ~5.282e11 V/m

# Simulation time: 0 to 1.0 microseconds
t = np.linspace(0, 1.0e-6, 2000)

# Underdamped electric field equation
E = E0 * np.exp(-alpha * t) * np.sin(omega_d * t)

# Upper envelope for visual reference
envolvente_sup = E0 * np.exp(-alpha * t)

# Critical temporal milestones
E_peak = E0 * np.exp(-alpha * t_peak) * np.sin(omega_d * t_peak)
t_impact = 0.383e-6          # 383 ns (Kinetic impact of Tungsten ions)
E_impact = E0 * np.exp(-alpha * t_impact) * np.sin(omega_d * t_impact)

# =============================================================================
# PLOT CONFIGURATION
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(9, 5), dpi=100)

# Plot main curves (Y-axis scaled to units of 10^11 V/m)
ax.plot(t * 1e6, E / 1e11, color='#00239c', linewidth=1.8,
        label=r'$E(t) = E_0 \cdot e^{-\alpha t} \cdot \sin(\omega_d t)$')

ax.plot(t * 1e6, envolvente_sup / 1e11, color='#d62728', linestyle='--',
        linewidth=1.0, alpha=0.7,
        label=r'Attenuation Envelope ($E_0 e^{-\alpha t}$)')

# Marker and label for the initial peak
ax.scatter(t_peak * 1e6, E_peak / 1e11, color='black', zorder=5, s=30)
ax.axvline(x=t_peak * 1e6, color='gray', linestyle=':', linewidth=0.8)
ax.text(t_peak * 1e6 + 0.015, E_peak / 1e11 + 0.35,
        r'$\mathbf{t_{peak} = 21.73\ ns}$' + '\n' + r'$E_{peak} = 5.0 \times 10^{11}\ \mathrm{V/m}$',
        fontsize=11, color='black', weight='normal', va='top')

# Marker and vertical line for the ionic impact (383 ns)
ax.scatter(t_impact * 1e6, E_impact / 1e11, color='#e67e22', marker='D', s=35,
           zorder=5, label='Ion Impact ($383\ \mathrm{ns}$)')
ax.axvline(x=t_impact * 1e6, color='#e67e22', linestyle=':', linewidth=1.0)

# Axes formatting, limits, and grids
ax.set_title('Temporal Evolution of the Residual Electromagnetic Pulse (REMP)',
             fontsize=12, pad=12, weight='bold')
ax.set_xlabel(r'Time ($\mu\mathrm{s}$)', fontsize=12)
ax.set_ylabel(r'Electric Field ($10^{11}\ \mathrm{V/m}$)', fontsize=12)

ax.set_xlim(-0.02, 1.0)
ax.set_ylim(-5.5, 6.0)

ax.tick_params(axis='both', labelsize=12)
ax.grid(True, which='both', linestyle='-', linewidth=0.4, alpha=0.5)
ax.axhline(0, color='black', linewidth=0.7)

ax.legend(loc='upper right', frameon=True, facecolor='white',
          edgecolor='gainsboro', fontsize=11)

plt.tight_layout()
plt.show()
