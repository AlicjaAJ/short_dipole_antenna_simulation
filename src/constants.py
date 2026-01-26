# src/constants.py
"""
Physical constants used in the simulation
"""
import numpy as np

C = 3e8                    # Speed of light [m/s]
MU_0 = 4 * np.pi * 1e-7   # Permeability of free space [H/m]
EPSILON_0 = 8.854e-12      # Permittivity of free space [F/m]
ETA = 377 # Intrinsic impedence of free-space [Ohm]

"""
Antenna parameters
"""
ef = 0.9 # theoretical efficiency of the antenna

"""
Simulation parameters
"""
FREQUENCY = 400e6          # 400 MHz
LENGTH = 1                 # 1 m
CURRENT = 1                # 1 A