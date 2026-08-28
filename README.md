# Height Profile Approximation Analysis

A Python project developed for the **Numerical Methods** course, focused on implementing and analyzing Lagrange polynomial interpolation and cubic spline interpolation using real-world topographic elevation profiles (Mount Everest and Tczew–Starogard).

## Project Overview

The main objective of this project is to approximate continuous height profiles from discrete topographic route datasets. The project examines how the choice of interpolation method, the distribution of nodes and the total number of sampling points affect the accuracy and stability of the reconstructed profile.

Implemented methods:
* **Lagrange Polynomial Interpolation**: Fits a single high-degree polynomial passing through all selected interpolation nodes. Evaluated using both uniform spacing and Chebyshev nodes of the second kind to combat numerical instability.
* **Cubic Splines Interpolation**: Constructs a smooth curve composed of piecewise third-degree polynomials for each subinterval. Ensures continuity up to the second derivative across internal nodes with natural boundary conditions.

## Technologies
* **Language**: Python 3
* **Libraries**: `pandas` for reading and preprocessing elevation data, `matplotlib.pyplot` for visualization of height profiles and interpolation nodes, `numpy` for vector operations and numerical array processing

## Key Features
* **Analysis of Runge's Phenomenon**: Demonstrates severe boundary oscillations when applying Lagrange interpolation with high numbers of equidistant nodes (e.g., $N=21, 43$).
* **Mitigation via Chebyshev Nodes**: Re-evaluates Lagrange interpolation using Chebyshev nodes of the second kind ($x_i = \cos(\frac{(i-1)\pi}{N-1})$), which significantly clusters nodes near interval boundaries and eliminates edge instability.
* **Cubic Spline Reliability**: Proves that cubic splines yield stable, highly accurate profile reconstructions even on terrain with frequent elevation changes (e.g., Tczew–Starogard) without suffering from runaway oscillations.
* **Comparative Visualizations**: Automatically generates comparative plots contrasting raw input data against $5$, $11$, $21$, and $43$ interpolation nodes.

## Report
The detailed description of the algorithms, results and diagrams are presented in the project report.
**[View the full report (sprawozdanie.pdf)](Sprawozdanie.pdf)**

## Setup and Execution
1. Install required libraries:
```bash
pip install pandas matplotlib numpy
```
2. Use provided height profiles dataset.
3. Run the script:

```bash
python main.py
```
The generated plots will appear in the `plots/` folder.

## Key Conclusions
Empirical evaluation reveals that Lagrange interpolation on equidistant nodes becomes unstable at high node counts, causing severe boundary oscillations (Runge's phenomenon) that heavily distort steep terrain profiles. Switching to Chebyshev node distributions eliminates these edge oscillations and stabilizes high-degree polynomial curves, though it may still smooth out localized features. Overall, cubic spline interpolation proves to be the most accurate and reliable method, delivering smooth, detailed profile reconstructions without introducing artificial artifacts or numerical divergence.



