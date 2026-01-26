# Short Dipole Antenna Electromagnetic Field Simulator
This project is a Python-based electromagnetic simulation tool for analyzing and visualizing the behaiour of short dipole antennas. It is nothing groundbreaking, as it is an educational project which I used to increase my theoretical understanding of antenna radiation patterns,
field distribution, and power characteristinc, but in the begginer-firiendly short-dipole approximation environment. (So maybe in the future I'll build real antenna)

## Table of Context
- [Overview](#overview)
- [Theoretical Background](#theoretical-background)
- [Completion Status](#completion-status)
- [Installation](#installation)
- [Usage Examples](#usage-examples)
- [Project Structure](#project-structure)
- [Limitations](#limitations)
- [References](#references)

## Overview
As mentioned obove, this project is **strictly theoretical simulation** of a Short Dipole/Hertzian Dipole/Small Dipole antenna, derived from classic electromagnetic theory (so please, don't try to build the antenna using provided parameters). It computes and visualizes generated electromagnetic field in three-dimensional space.

### The question of "Why?"
- Understanding basic antenna theory and electromagnetic wave propagation
- Visualize near-field and far0field radiation patterns
- Analyze power density distribution and Poynting vectors
- Foundation for more complex antenna simulations

## Theoretical Background
### Antenna Model

### Field Regions around an Antenna

### Elevation and Azimuth Plane Pattern
#### Elevation Plane
The Elevation Plane (E-Plane) visualizes the antenna radiation pattern in X-Z plane (when ϕ=0°) as a function of elevation angle θ=[0°, 360°]. The analysis of antenna energy pattern is crucial for coverage analysis: determining, if antenna covers high-elevation angless, determining nulls and optimizing positoning.
#####
The code normalizes the radiation pattern to 0 dB at the maximum radiation point, so that IEEE standards are met. It also simplifies identifying the relative strength of radiation in different directions.
<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="visualization_images/Elevation_pattern.png" alt="Simulated Short Dipole" width="100%">
      <br>
      <strong>Simulated Short Dipole Pattern</strong>
      <br>
      <em>Generated from theoretical model</em>
    </td>
    <td align="center" width="50%">
      <img src="visualization_images/real_elevation_pattern.png" alt="Real Short Dipole" width="100%">
      <br>
      <strong>Real Dipole Pattern</strong>
      <br>
      <em>Source: <a href="https://www.mpantenna.com/antenna-gain-and-radiation-patterns/">MP Antenna</a></em>
    </td>
  </tr>
</table>


## Completion Status
```
short_dipole_antenna/
├── src/
│   ├── __init__.py                   # Empty
│   ├── constants.py                  # Fully implemented
│   ├── antenna.py                    # Fully implemented
│   ├── field_regions.py              # Fully implemented
│   ├── visualization.py              # Partially implemented
│   ├── animation.py                  # Not implemented
│   └── multi_antenna.py              # Not implemented
├── examples/
│   ├── simulate_400mhz.py            # Not implemented
│   ├── animate_wave_propagation.py   # Not implemented
│   └── multi_antenna_interference.py # Not implemented
├── run_simulations.py                # Not implementeed
├── requirements.txt
└── README.md
```
## Installation

## Usage Examples

## Project Structure

## Limitations

## References




