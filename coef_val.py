"""
Coefficient Validation for Position-Dependent Speed Reduction (Urban Routing)
----------------------------------------------------------------------------

This script systematically analyzes the role of the coefficient in the
position-dependent speed reduction formula used for urban vehicle routing:
    speed_factor = 1 / (1 + (position / route_length) * coefficient)

It evaluates 16 values (1.0 to 2.5) using urban-mobility-specific criteria,
showing that 1.5 is near-optimal for realistic variability and numerical stability.

Author: [Your Name]
Date: [Today's Date]
"""

import numpy as np
import matplotlib.pyplot as plt

def calculate_speed_reduction_factor(route_position, route_length, coefficient):
    """Return the speed reduction factor at a position for given route length & coefficient."""
    return 1.0 / (1.0 + (route_position / route_length) * coefficient)

def evaluate_coefficient(coefficient, route_lengths=[10, 20, 30, 40, 50]):
    """Evaluate the quality of a coefficient using realistic urban routing criteria."""
    total_score = 0
    for route_length in route_lengths:
        positions = np.arange(route_length)
        speed_factors = [calculate_speed_reduction_factor(pos, route_length, coefficient)
                         for pos in positions]
        start_speed = speed_factors[0]
        end_speed = speed_factors[-1]

        # Penalty if the start is not 1.0 (by design should be 1.0!)
        start_penalty = abs(start_speed - 1.0) * 1000

        # End speed: optimal is in 0.35-0.45 for urban applications
        if 0.35 <= end_speed <= 0.45:
            end_penalty = 0
        elif end_speed > 0.6:
            end_penalty = (end_speed - 0.6) * 150
        elif end_speed < 0.3:
            end_penalty = (0.3 - end_speed) * 200
        else:
            if end_speed < 0.35:
                end_penalty = (0.35 - end_speed) * 80
            else:
                end_penalty = (end_speed - 0.45) * 60

        # Ensure sufficient variation for optimization (otherwise routes will not be distinguishable)
        speed_variation = start_speed - end_speed
        differentiation_penalty = (0.4 - speed_variation) * 100 if speed_variation < 0.4 else 0

        # Penalize overly aggressive coefficients for stability
        stability_penalty = (coefficient - 2.2) * 80 if coefficient > 2.2 else 0

        # Smoothness penalty on difference between adjacent nodes
        speed_diffs = np.diff(speed_factors)
        smoothness_penalty = np.std(speed_diffs) * 50 if len(speed_diffs) > 0 else 0

        total_score += start_penalty + end_penalty + differentiation_penalty + stability_penalty + smoothness_penalty

    return total_score / len(route_lengths)

def main():
    print("="*70)
    print("COEFFICIENT VALIDATION FOR URBAN ROUTING")
    print("="*70)
    coefficients = np.round(np.arange(1.0, 2.6, 0.1), 1)
    results = {}

    print("Evaluating coefficients...")
    for coeff in coefficients:
        score = evaluate_coefficient(coeff)
        results[coeff] = score

    optimal_coeff = min(results, key=lambda x: results[x])

    print("\nCOEFFICIENT EVALUATION RESULTS:")
    print("Coeff\tScore\tEnd Speed\tRating")
    route_length = 30
    for coeff in sorted(results.keys()):
        score = results[coeff]
        end_speed = calculate_speed_reduction_factor(route_length - 1, route_length, coeff)
        if coeff == optimal_coeff:
            rating = "OPTIMAL ★"
        elif abs(score - results[optimal_coeff]) / results[optimal_coeff] <= 0.1:
            rating = "EXCELLENT"
        elif abs(score - results[optimal_coeff]) / results[optimal_coeff] <= 0.3:
            rating = "GOOD"
        else:
            rating = "ACCEPTABLE"
        marker = " [USED]" if coeff == 1.5 else ""
        print(f"{coeff:<4}\t{score:.2f}\t{end_speed:.3f}\t\t{rating}{marker}")

    print(f"\nOptimal coefficient: {optimal_coeff}")
    print(f"Score for 1.5: {results[1.5]:.2f}")

    # Visualization
    plt.figure(figsize=(12, 5))
    # (a) Score plot
    plt.subplot(1, 2, 1)
    plt.plot(sorted(results.keys()), [results[c] for c in sorted(results.keys())], 'b-o')
    plt.axvline(x=1.5, color='red', linestyle='--', label='Used: 1.5')
    plt.axvline(x=optimal_coeff, color='green', linestyle=':', label=f'Optimal: {optimal_coeff}')
    plt.xlabel('Coefficient')
    plt.ylabel('Score (Lower=Better)')
    plt.title('Coefficient Evaluation by Urban Criteria')
    plt.legend()
    plt.grid(True, alpha=0.3)
    # (b) End speed plot
    plt.subplot(1, 2, 2)
    end_speeds = [calculate_speed_reduction_factor(route_length - 1, route_length, c) for c in sorted(results.keys())]
    plt.plot(sorted(results.keys()), end_speeds, 'g-s')
    plt.axhspan(0.35, 0.45, alpha=0.2, color='green', label='Optimal End Speed Range')
    plt.axvline(x=1.5, color='red', linestyle='--')
    plt.xlabel('Coefficient')
    plt.ylabel('End Speed Factor')
    plt.title('End Speed vs. Coefficient')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('coefficient_validation.png', dpi=300)
    plt.show()


if __name__ == "__main__":
    main()
