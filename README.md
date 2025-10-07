# Coefficient Selection Validation for Position-Dependent Speed Reduction (Urban Routing)

This repository contains a script and analysis to validate the engineering choice of coefficient **1.5** in the following speed reduction formula used for urban vehicle routing:

speed_factor = 1.0 / (1.0 + (position / route_length) * coefficient)


The script evaluates 16 coefficient values (1.0–2.5) using explicit urban-mobility-specific criteria, focused on:

- Ensuring route diversity for multi-objective optimization
- Achieving realistic intra-route speed decrease (targeting end speed 0.35–0.45)
- Maintaining computational and numerical stability

## How it works

1. **Evaluates coefficients** using start/end speed, route differentiation, and stability requirements as for large-scale urban networks.
2. **Ranks and highlights** the optimal region and practical choices (including 1.5).
3. **Visualizes** both balance scores and end speed vs. coefficient.

## How to run

1. Install dependencies:

pip install numpy matplotlib

2. Run the script:

python coefficient_validation.py

3. The script prints evaluation results and generates a figure `coefficient_validation.png` for paper inclusion.

## Scientific justification

- **1.5 is excellent for urban routing:** This coefficient delivers an end speed in the target range for realistic intra-route speed change and enables robust route diversity critical for multi-objective optimization.
- **Post-hoc validation:** The script provides full transparency and reproducibility for reviewers/readers.

## Output

- Console report summarizing coefficient performance
- Visualization comparing score and end speed for all tested coefficients

---

For any questions or use in academic referencing, please cite:
*Marzouk Mohamed Amine, "Comprehensive Evolutionary Multi-Objective Vehicle Routing for Holistic Smart Mobility", Cluster Computing, 2025.*
