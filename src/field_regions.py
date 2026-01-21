# src/field_regions.py

"""
The boundries for fild regions for the model
The usuall field region boundries, as presented in "ELECTENG 721 Radio Systems ELECTENG 737 Advanced Radio Systems"
p.3 are invalid for short dipole antenna approximation (as D << wavelength).
But we use them anyway because a. exact boundries are not well defined in literature we read,
b. they are good enough for this project (READ: they are good enough to demonstrate that we
approximately know what we are doing)
"""

import numpy as np

class FieldRegions:

    def __init__(self, antenna, scale_factor = 5.0):
        
        self.antenna = antenna # where antenna is a ShortDipoleAntenna
        self.wavelength = antenna.wavelength # [m]
        self.D = antenna.length * scale_factor # largest physical dimension of the antenna. for the visualization purpose, it is scaled 5x bigger

    # Determining the field regions boundries.
    # If R <  reactive_near_field_boundry -> withing reactive near-field region
    # If reactive_near_field_boundry < R < radiating_near_field_boundry -> within radiating near-field region
    # If R > reactive_near_field_boundr -> within far-field reqion
    def reactive_near_field_boundry(self):
        return 0.62 * np.sqrt(self.D**3 / self.wavelength)
    
    def radiating_near_field_boundry(self):
        return 2 * self.D**2 / self.wavelength
    
    def far_field_boundry(self):
        return self.radiating_near_field_boundry()
    
    # Returns all region boundries listed in the tuple
    def get_all_region_boundries(self):
        r1 = self.reactive_near_field_boundry()
        r2 = self.radiating_near_field_boundry()
        return (r1, r2, r2)
    
    # Classifiec within what region the point with distace r is located
    # If r == r1 or r2 (meaning: point is position ON the boundry [not very likely, but not
    # impossible scenario])... well, something for sure happens, but we are not yet sure what
    # hence, in this model we assume that if r == r1 or r2, the point falls within 
    # Radiating nearr-field region
    def get_region(self, r):
        r1 = self.reactive_near_field_boundry()
        r2 = self.radiating_near_field_boundry()

        if r < r1:
            return "Reactive near-field"
        elif r1 <= r <= r2:
            return "Radiating near-field"
        else:
            return "Far-field"
