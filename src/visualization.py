# src/visualization.py

import numpy as np
import matplotlib.pyplot as plt

def plot_2d_pattern(antenna, radius = 1):
    """
    Function plotting far-field pattern in the elevated plane and azimuth plane,
    Shows two plots in the correct antenna orientation:
    Plot on the left: Elevated plane (E-plane, X-Z plane)
    Plot on the right: Azimuth plane (H-plane, X-Y plane)

    Arguments:
        antenna: the instance of ShortDipoleAntenna class
        radius: distance for the pattern visualization given in wavelengths
    """

    # Creating a figure to diplay plots on
    fig = plt.figure(figsize = (16, 7))

    # ELEVATION PLACE
    
