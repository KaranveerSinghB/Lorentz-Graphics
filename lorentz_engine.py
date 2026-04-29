import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# =====================================================================
# 1. THE PHYSICS ENGINE (NON-UNIFORM MAGNETIC FIELD)
# =====================================================================
def get_magnetic_field(pos, B0, alpha=0.3):
    """
    Creates a 'Magnetic Bottle' where the field pinches at the Z-axis ends.
    This causes the Magnetic Mirror effect used in Fusion Reactors and Earth's Magnetosphere.
    """
    x, y, z = pos
    Bx = -B0 * alpha * x * z
    By = -B0 * alpha * y * z
    Bz = B0 * (1 + alpha * z**2)
    return np.array([Bx, By, Bz])

# =====================================================================
# 2. THE COMPUTATIONAL ALGORITHM (RUNGE-KUTTA 4)
# =====================================================================
def rk4_step(r, v, dt, q, m, B0, alpha):
    """Industry-standard numerical integration for highest accuracy."""
    def derivatives(r_vec, v_vec):
        B = get_magnetic_field(r_vec, B0, alpha)
        acceleration = (q / m) * np.cross(v_vec, B)
        return v_vec, acceleration

    dr1, dv1 = derivatives(r, v)
    dr2, dv2 = derivatives(r + 0.5 * dr1 * dt, v + 0.5 * dv1 * dt)
    dr3, dv3 = derivatives(r + 0.5 * dr2 * dt, v + 0.5 * dv2 * dt)
    dr4, dv4 = derivatives(r + dr3 * dt, v + dv3 * dt)

    r_new = r + (dt / 6.0) * (dr1 + 2*dr2 + 2*dr3 + dr4)
    v_new = v + (dt / 6.0) * (dv1 + 2*dv2 + 2*dv3 + dv4)
    return r_new, v_new

def calculate_trajectory(v_perp, v_parallel, B0, alpha=0.3, steps=12000, dt=0.015):
    """Generates the full 3D array of the particle's path."""
    positions = np.zeros((steps, 3))
    r = np.array([1.0, 0.0, 0.0])  # Start position
    v = np.array([0.0, v_perp, v_parallel]) # Initial velocity vector
    q, m = 1.0, 1.0 # Charge and Mass
    
    for i in range(steps):
        positions[i] = r
        r, v = rk4_step(r, v, dt, q, m, B0, alpha)
        
    return positions

# =====================================================================
# 3. THE INTERACTIVE UI & GRAPHICS PIPELINE
# =====================================================================
# Setup the dark-mode presentation window
fig = plt.figure(figsize=(12, 9), facecolor='#121212')
plt.subplots_adjust(left=0.05, bottom=0.3) # Make room for UI sliders

ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('#121212')

# Styling the 3D grid
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.zaxis.label.set_color('white')
ax.set_title('Advanced Lorentz Engine: Magnetic Mirror Trapping', color='white', pad=20, fontsize=14)

# Hide grid panes for a sleek space aesthetic
ax.xaxis.set_pane_color((0.0, 0.0, 0.0, 0.0))
ax.yaxis.set_pane_color((0.0, 0.0, 0.0, 0.0))
ax.zaxis.set_pane_color((0.0, 0.0, 0.0, 0.0))

# Initialize the empty trajectory line
line, = ax.plot([], [], [], color='#00ffff', lw=1.5, label='Trapped Particle (Plasma)')
ax.legend(facecolor='black', labelcolor='white')

# Define the UI Sliders
axcolor = '#222222'
ax_b0 = plt.axes([0.2, 0.15, 0.6, 0.02], facecolor=axcolor)
ax_vperp = plt.axes([0.2, 0.10, 0.6, 0.02], facecolor=axcolor)
ax_vpar = plt.axes([0.2, 0.05, 0.6, 0.02], facecolor=axcolor)

slider_b0 = Slider(ax_b0, 'Magnetic Field (B0)', 0.5, 3.0, valinit=1.5, color='#00aaff')
slider_vperp = Slider(ax_vperp, 'Perpendicular Vel', 0.5, 4.0, valinit=2.5, color='#ff00ff')
slider_vpar = Slider(ax_vpar, 'Parallel Vel (Z-axis)', 0.1, 2.5, valinit=0.7, color='#ffff00')

# Text colors for sliders
for slider in [slider_b0, slider_vperp, slider_vpar]:
    slider.label.set_color('white')
    slider.valtext.set_color('white')

def update(val):
    """Callback function triggered whenever a slider is moved."""
    B0 = slider_b0.val
    vp = slider_vperp.val
    vz = slider_vpar.val
    
    # Recalculate physics instantly
    pos = calculate_trajectory(vp, vz, B0)
    
    # Redraw graphics
    line.set_data(pos[:, 0], pos[:, 1])
    line.set_3d_properties(pos[:, 2])
    
    # Keep the camera boundaries locked so the visual scale doesn't warp
    ax.set_xlim([-4, 4])
    ax.set_ylim([-4, 4])
    ax.set_zlim([-6, 6])
    
    fig.canvas.draw_idle()

# Connect sliders to the update function
slider_b0.on_changed(update)
slider_vperp.on_changed(update)
slider_vpar.on_changed(update)

# Draw the initial state
update(None)

# Launch the interactive engine
plt.show()