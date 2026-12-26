# Residual Electromagnetic Pulse (REMP) — Temporal Field Simulation

This component implements the analytical definition and computational modeling of the electric field's transient evolution for an underdamped **Residual Electromagnetic Pulse (REMP)**. It evaluates the pulse's oscillatory behavior, critical peak parameters, and subsequent exponential attenuation dynamics for an RLC circuit ($R = 10\ \Omega$, $L = 2\ \mu\text{H}$, $C = 100\text{ pF}$).

## 📊 Visual Output

The script renders a high-precision, annotated 2D plot tracking the pulse timeline:
* **Pulse Evolution Curve:** A continuous tracking of the underdamped electric field $E(t) = E_0 \cdot e^{-\alpha t} \cdot \sin(\omega_d t)$ scaled in units of $10^{11}\text{ V/m}$ across an analytical window of $0$ to $1.0\ \mu\text{s}$.
* **Attenuation Envelope:** A dashed reference line mapping the upper exponential decay $E_0 e^{-\alpha t}$ of the pulse amplitude.
* **Critical Transient Milestones:** Integrated visual landmarks mapping the absolute initial peak condition ($t_{\text{peak}} = 21.73\text{ ns}$ at $E_{\text{peak}} = 5.0 \times 10^{11}\text{ V/m}$) and the subsequent kinetic impact threshold of Tungsten ions at $t = 383\text{ ns}$.ññññ

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Evaluates underdamped transient behavior combining a pre-exponential scale factor ($E_0 \approx 5.282 \times 10^{11}\text{ V/m}$), an attenuation constant ($\alpha = 2.5 \times 10^6\text{ s}^{-1}$), and an underdamped angular frequency ($\omega_d = 7.067 \times 10^7\text{ rad/s}$, approx. $11.25\text{ MHz}$).
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Processes a vectorized, equidistant 2000-point observation timeline array to ensure optimal resolution and curve smoothing across the microsecond viewport.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
```bash
pip install numpy matplotlib
```

2. Run the computational script:
```bash
python residual_electromagnetic_pulse_graph.py
```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
