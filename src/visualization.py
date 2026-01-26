# src/visualization.py

import numpy as np
import matplotlib.pyplot as plt

def plot_elevation_plane(antenna):
    """
    Function plotting far-field pattern in the elevated plane in the correct antenna orientation (E-plane, X-Z plane):
    IMPORTANT!!!!! tHE VISUALIZATION WORKS ONLY FOR FAR-FIELD APPROXIMATION

    Arguments:
        antenna: the instance of ShortDipoleAntenna class
    """

    # Creating a figure to diplay plots on
    fig = plt.figure(figsize = (8, 8))
    ax = fig.add_subplot(111, projection="polar")

    # Defining domain for theta
    theta = np.linspace(0, 2 * np.pi, 360)

    # Determining the distance r for which the pattern is found (r is set to be exactly 10 times bigger) than the
    # wavelength of the function to obay short dipole approximation (Otherwise model breaks, I have to fix it)
    r_meters = 10 * antenna.wavelength

    # The visible elctromagnetic field pattern (NOTE: BECAUSE OF THE APPROXIMATION, WHEN WE INPUT NUMBER R < 6, THE DIAGRAM KINDA)
    pattern = antenna.all_regions_electromagnetic_field_pattern(r_meters, theta)
    pattern_norm = np.abs(pattern) / np.max(pattern) # Normalized pattern

    pattern_db = 20 * np.log10(pattern_norm + 1e-10)
    pattern_db = np.maximum(pattern_db, -40)


    # MAKING PLOT
    ax.plot(theta, pattern_db, 'k-', linewidth=3)

    ax.set_theta_zero_location('N')
    ax.set_theta_direction(-1)
    ax.grid(True, linestyle=':', linewidth=1, color='gray')


    # Title
    ax.set_title(f"Elevation Plane (E-plane)\n"
                 f"f = {antenna.frequency/1e6} MHz ",
                 fontsize=14, fontweight='bold')

    return fig

# TEST

if __name__ == "__main__":
    import sys
    import os

    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    sys.path.insert(0, parent_dir)

    from src.antenna import ShortDipoleAntenna
    from src.constants import FREQUENCY, LENGTH, CURRENT

    antenna = ShortDipoleAntenna(LENGTH, FREQUENCY, CURRENT)
    test = plot_elevation_plane(antenna)
    test.show()

    input("press some key to end")
    plt.close

