# Unified 3D Lorentz Force & Magnetic Confinement Engine

**Live Interactive Demo:** (https://karanveersinghb.github.io/Lorentz-Graphics/)

A real-time, GPU-accelerated 3D physics simulation engine built with **WebGL** and **Three.js** to model charged particle trajectories across uniform and non-uniform magnetic fields[cite: 5]. Designed to bridge subatomic plasma confinement and planetary magnetospheric physics within a single browser-based environment, the engine features a **4th-Order Runge-Kutta (RK4)** numerical solver, live energy-conservation telemetry, and an interactive **RK4 vs. Explicit Euler** stability comparison[cite: 5, 6].


## Key Features

* **Multi-Scale Physics Presets:**
  * **Van Allen Belt (NASA Mode):** Models high-energy solar wind electrons trapped within Earth's magnetospheric magnetic mirror geometry[cite: 6].
  * **Plasma Trap (CERN Mode):** Scales parameters to high-intensity magnetic confinement regimes used to isolate superheated plasma from containment walls[cite: 6, 7].
  * **Experimental (Custom):** Real-time manipulation of particle charge ($q$), mass ($m$), base field intensity ($B_0$), perpendicular velocity ($v_\perp$), and parallel velocity ($v_\parallel$)[cite: 6].
* **Parametric Field Topologies:** Toggle instantaneously between a **Uniform Field** (infinite constant-radius helix) and a **Magnetic Bottle** ($\alpha = 0.3$, creating axial pinch points that reflect particles)[cite: 6].
* **Numerical Integrator Benchmarking:** Switch live between **Runge-Kutta 4 (RK4)** and **Explicit Euler (1st Order)** to observe numerical drift and artificial energy injection in real time.
* **Live Telemetry HUD:** Tracks instantaneous Kinetic Energy ($KE$), relative energy drift ($\Delta E / E_0$), local Larmor radius ($r_L$), and pitch angle ($\theta$).
* **GPU Memory Management:** Uses a sliding-window vertex buffer (`MAX_POINTS = 6000`) with explicit `THREE.BufferGeometry.dispose()` deallocation per frame to prevent VRAM leaks during continuous runs.


## Mathematical Formulation

### 1. Lorentz Force & Spatial Magnetic Bottle
The engine integrates the relativistic/classical Lorentz equation of motion for a particle of charge $q$ and mass $m$[cite: 5]:

$$\mathbf{a} = \frac{q}{m}(\mathbf{v} \times \mathbf{B})$$

To model non-uniform magnetic mirror confinement without external mesh overhead, the magnetic field vector $\mathbf{B}(x, y, z)$ is parameterized by a spatial pinch factor $\alpha$:

$$\mathbf{B}(x, y, z) = \begin{bmatrix} -B_0 \alpha x z \\ -B_0 \alpha y z \\ B_0 (1 + \alpha z^2) \end{bmatrix}$$

When $\alpha = 0$, the field reduces to a uniform axial field $\mathbf{B} = B_0\hat{\mathbf{z}}$[cite: 6]. When $\alpha > 0$, increasing magnetic flux density at large $|z|$ generates an axial restoring force ($F_z \propto -\mu \frac{\partial B_z}{\partial z}$) that reflects particles back toward the midplane[cite: 6].

### 2. Numerical Stability (RK4 vs. Euler)
Because magnetic forces act strictly perpendicular to velocity ($\mathbf{F} \perp \mathbf{v}$), kinetic energy $KE = \frac{1}{2}mv^2$ must remain invariant. First-order Euler integration advances along linear tangents, systematically overshooting curved trajectories and injecting artificial energy ($\Delta E / E_0 > 15\%$). By evaluating four weighted derivative samples ($k_1, k_2, k_3, k_4$) per step ($\Delta t = 0.015$), RK4 holds relative energy drift below $10^{-4}\%$ across thousands of mirror reflections[cite: 6].

---

## Repository Contents

* [`index.html`](./index.html) — Self-contained WebGL / Three.js simulation engine and RK4 physics solver[cite: 2].
* [`Computer Graphics Research Paper.pdf`](./Computer%20Graphics%20Research%20Paper.pdf) — Full technical manuscript detailing the mathematical formulation, rendering pipeline, and applications[cite: 2, 5].
* [`Electromagnetism Visualization Graphics.pdf`](./Electromagnetism%20Visualization%20Graphics.pdf) — Presentation deck summarizing the architecture and physical regimes[cite: 2].

---

## Running Locally

No build tools or package installations are required. Clone the repository and open `index.html` in any WebGL-enabled browser:

```bash
git clone [https://github.com/KaranveerSinghB/Lorentz-Graphics.git](https://github.com/KaranveerSinghB/Lorentz-Graphics.git)
cd Lorentz-Graphics
