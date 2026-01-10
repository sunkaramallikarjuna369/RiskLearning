"""
Chapter 1: Introduction to Risk - Risk Probability Calculator
Financial Risk Masterclass - Paper 20B

This module demonstrates the difference between risk (measurable) and 
uncertainty (unmeasurable) using Monte Carlo simulation.

Requirements:
    pip install numpy matplotlib

Usage:
    python chapter1_risk_simulation.py
"""

import numpy as np
try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False
    print("Note: matplotlib not installed. Visualization will be skipped.")


def simulate_risk(probability, num_trials=10000):
    """
    Simulate risk events and calculate statistics using Monte Carlo simulation.
    
    Parameters:
    -----------
    probability : float
        Chance of event occurring (0-1)
    num_trials : int
        Number of simulations to run
    
    Returns:
    --------
    dict : Statistics about the risk simulation
    """
    # Simulate events
    events = np.random.random(num_trials) < probability
    
    # Calculate statistics
    actual_rate = events.mean()
    std_dev = events.std()
    
    # Confidence interval (95%)
    ci_lower = actual_rate - 1.96 * std_dev / np.sqrt(num_trials)
    ci_upper = actual_rate + 1.96 * std_dev / np.sqrt(num_trials)
    
    return {
        'expected_probability': probability,
        'simulated_rate': round(actual_rate, 4),
        'std_deviation': round(std_dev, 4),
        'confidence_interval': (round(ci_lower, 4), round(ci_upper, 4)),
        'events_occurred': int(events.sum()),
        'total_trials': num_trials
    }


def risk_vs_uncertainty_demo():
    """
    Demonstrate the difference between risk and uncertainty.
    
    Risk: Can be quantified with probabilities (e.g., dice roll)
    Uncertainty: Cannot be quantified (e.g., new technology impact)
    """
    print("=" * 60)
    print("RISK vs UNCERTAINTY DEMONSTRATION")
    print("=" * 60)
    
    print("\n=== RISK (Measurable) ===")
    print("Example: Dice roll probability")
    print("-" * 40)
    
    # Risk: We know the probability
    dice_prob = 1/6  # Probability of rolling a 6
    result = simulate_risk(dice_prob)
    
    print(f"Expected P(rolling 6): {dice_prob:.4f} (16.67%)")
    print(f"Simulated rate: {result['simulated_rate']:.4f} ({result['simulated_rate']*100:.2f}%)")
    print(f"95% Confidence Interval: {result['confidence_interval']}")
    print(f"Events occurred: {result['events_occurred']} out of {result['total_trials']}")
    
    print("\n=== UNCERTAINTY (Unmeasurable) ===")
    print("Example: New technology disruption")
    print("-" * 40)
    print("Cannot assign probability - use scenarios instead:")
    
    scenarios = {
        'Best case': 'Gradual adoption, time to adapt',
        'Base case': 'Moderate disruption, some job losses',
        'Worst case': 'Rapid disruption, major restructuring'
    }
    
    for scenario, description in scenarios.items():
        print(f"  {scenario}: {description}")
    
    print("\n" + "=" * 60)
    print("KEY INSIGHT (Frank Knight, 1921)")
    print("=" * 60)
    print("Risk is quantifiable - we can calculate expected outcomes.")
    print("Uncertainty is unquantifiable - we must use judgment and scenarios.")
    print("Banks deal with both: credit risk can be modeled,")
    print("but a pandemic's impact cannot be precisely predicted.")


def visualize_risk_simulation(probability=0.1667, num_simulations=100):
    """
    Visualize multiple risk simulations to show convergence to expected value.
    """
    if not HAS_MATPLOTLIB:
        print("Matplotlib not available. Skipping visualization.")
        return
    
    results = []
    for i in range(1, num_simulations + 1):
        trials = i * 100
        result = simulate_risk(probability, trials)
        results.append({
            'trials': trials,
            'rate': result['simulated_rate']
        })
    
    trials = [r['trials'] for r in results]
    rates = [r['rate'] for r in results]
    
    plt.figure(figsize=(10, 6))
    plt.plot(trials, rates, 'b-', alpha=0.7, label='Simulated Rate')
    plt.axhline(y=probability, color='r', linestyle='--', label=f'Expected ({probability:.4f})')
    plt.xlabel('Number of Trials')
    plt.ylabel('Simulated Probability')
    plt.title('Law of Large Numbers: Convergence to Expected Probability')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('risk_simulation.png', dpi=150)
    plt.show()
    print("\nVisualization saved as 'risk_simulation.png'")


def calculate_expected_loss(probability, loss_amount, num_exposures=1):
    """
    Calculate expected loss for a risk event.
    
    Parameters:
    -----------
    probability : float
        Probability of loss occurring
    loss_amount : float
        Amount of loss if event occurs
    num_exposures : int
        Number of independent exposures
    
    Returns:
    --------
    dict : Expected loss calculations
    """
    expected_loss_single = probability * loss_amount
    expected_loss_total = expected_loss_single * num_exposures
    
    return {
        'probability': probability,
        'loss_amount': loss_amount,
        'num_exposures': num_exposures,
        'expected_loss_per_exposure': round(expected_loss_single, 2),
        'total_expected_loss': round(expected_loss_total, 2)
    }


if __name__ == "__main__":
    # Run the demonstration
    risk_vs_uncertainty_demo()
    
    print("\n" + "=" * 60)
    print("EXPECTED LOSS CALCULATION")
    print("=" * 60)
    
    # Example: Loan default risk
    loan_default = calculate_expected_loss(
        probability=0.05,  # 5% default rate
        loss_amount=100000,  # $100,000 loan
        num_exposures=1000  # 1000 loans
    )
    
    print("\nExample: Loan Portfolio Risk")
    print(f"Default probability: {loan_default['probability']*100}%")
    print(f"Loan amount: ${loan_default['loss_amount']:,}")
    print(f"Number of loans: {loan_default['num_exposures']}")
    print(f"Expected loss per loan: ${loan_default['expected_loss_per_exposure']:,}")
    print(f"Total expected loss: ${loan_default['total_expected_loss']:,}")
    
    # Visualize if matplotlib is available
    print("\n" + "=" * 60)
    print("VISUALIZATION")
    print("=" * 60)
    visualize_risk_simulation()
