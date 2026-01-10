"""
Chapter 2: Banking Risks - Value at Risk (VaR) Calculator
Financial Risk Masterclass - Paper 20B

This module calculates Value at Risk using multiple methods:
1. Historical VaR
2. Parametric (Variance-Covariance) VaR
3. Monte Carlo VaR

Requirements:
    pip install numpy pandas matplotlib scipy

Usage:
    python chapter2_var_calculator.py
"""

import numpy as np
try:
    import pandas as pd
    HAS_PANDAS = True
except ImportError:
    HAS_PANDAS = False

try:
    from scipy import stats
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


class VaRCalculator:
    """
    Value at Risk Calculator for portfolio risk assessment.
    
    VaR answers: "What is the maximum loss over a given time period
    at a given confidence level?"
    """
    
    def __init__(self, returns, confidence_level=0.95):
        """
        Initialize VaR calculator.
        
        Parameters:
        -----------
        returns : array-like
            Historical returns (daily, weekly, etc.)
        confidence_level : float
            Confidence level (e.g., 0.95 for 95%)
        """
        self.returns = np.array(returns)
        self.confidence_level = confidence_level
        self.alpha = 1 - confidence_level
    
    def historical_var(self):
        """
        Calculate Historical VaR using percentile method.
        
        This method uses actual historical returns to estimate VaR.
        """
        var = np.percentile(self.returns, self.alpha * 100)
        return abs(var)
    
    def parametric_var(self):
        """
        Calculate Parametric (Variance-Covariance) VaR.
        
        Assumes returns are normally distributed.
        """
        if not HAS_SCIPY:
            print("scipy not available. Using approximation.")
            z_score = 1.645 if self.confidence_level == 0.95 else 2.326
        else:
            z_score = stats.norm.ppf(self.confidence_level)
        
        mean = np.mean(self.returns)
        std = np.std(self.returns)
        
        var = mean - z_score * std
        return abs(var)
    
    def monte_carlo_var(self, num_simulations=10000):
        """
        Calculate Monte Carlo VaR using simulation.
        
        Generates random scenarios based on historical distribution.
        """
        mean = np.mean(self.returns)
        std = np.std(self.returns)
        
        # Generate random returns
        simulated_returns = np.random.normal(mean, std, num_simulations)
        
        var = np.percentile(simulated_returns, self.alpha * 100)
        return abs(var)
    
    def expected_shortfall(self):
        """
        Calculate Expected Shortfall (Conditional VaR).
        
        ES is the expected loss given that the loss exceeds VaR.
        Also known as CVaR or Average VaR.
        """
        var = self.historical_var()
        losses_beyond_var = self.returns[self.returns < -var]
        
        if len(losses_beyond_var) == 0:
            return var
        
        es = abs(np.mean(losses_beyond_var))
        return es
    
    def calculate_all(self, portfolio_value=1000000):
        """
        Calculate all VaR measures and convert to monetary values.
        
        Parameters:
        -----------
        portfolio_value : float
            Total portfolio value
        
        Returns:
        --------
        dict : All VaR measures
        """
        hist_var = self.historical_var()
        param_var = self.parametric_var()
        mc_var = self.monte_carlo_var()
        es = self.expected_shortfall()
        
        return {
            'confidence_level': f"{self.confidence_level*100}%",
            'historical_var_pct': f"{hist_var*100:.2f}%",
            'historical_var_amount': f"${portfolio_value * hist_var:,.2f}",
            'parametric_var_pct': f"{param_var*100:.2f}%",
            'parametric_var_amount': f"${portfolio_value * param_var:,.2f}",
            'monte_carlo_var_pct': f"{mc_var*100:.2f}%",
            'monte_carlo_var_amount': f"${portfolio_value * mc_var:,.2f}",
            'expected_shortfall_pct': f"{es*100:.2f}%",
            'expected_shortfall_amount': f"${portfolio_value * es:,.2f}"
        }


def generate_sample_returns(num_days=252, annual_return=0.08, annual_volatility=0.20):
    """
    Generate sample daily returns for demonstration.
    
    Parameters:
    -----------
    num_days : int
        Number of trading days (252 = 1 year)
    annual_return : float
        Expected annual return
    annual_volatility : float
        Annual volatility (standard deviation)
    
    Returns:
    --------
    array : Daily returns
    """
    daily_return = annual_return / 252
    daily_volatility = annual_volatility / np.sqrt(252)
    
    returns = np.random.normal(daily_return, daily_volatility, num_days)
    return returns


def demonstrate_banking_risks():
    """
    Demonstrate the 7 types of banking risks.
    """
    print("=" * 60)
    print("THE 7 TYPES OF BANKING RISKS")
    print("=" * 60)
    
    risks = {
        '1. Credit Risk': {
            'definition': 'Risk of borrower defaulting on loan obligations',
            'example': 'Loan defaults, bond defaults, counterparty failures',
            'mitigation': 'Credit scoring, collateral, diversification'
        },
        '2. Market Risk': {
            'definition': 'Risk of losses due to market price movements',
            'example': 'Interest rate changes, forex fluctuations, equity prices',
            'mitigation': 'Hedging, VaR limits, stress testing'
        },
        '3. Liquidity Risk': {
            'definition': 'Risk of inability to meet short-term obligations',
            'example': 'Bank run, funding squeeze, asset fire sales',
            'mitigation': 'Liquidity buffers, LCR/NSFR compliance'
        },
        '4. Operational Risk': {
            'definition': 'Risk from failed processes, people, or systems',
            'example': 'Fraud, IT failures, human errors, natural disasters',
            'mitigation': 'Internal controls, BCP, insurance'
        },
        '5. Compliance Risk': {
            'definition': 'Risk of legal/regulatory penalties',
            'example': 'AML violations, KYC failures, regulatory breaches',
            'mitigation': 'Compliance programs, training, audits'
        },
        '6. Reputational Risk': {
            'definition': 'Risk of damage to bank\'s reputation',
            'example': 'Scandals, poor service, negative publicity',
            'mitigation': 'Ethics programs, customer service, PR management'
        },
        '7. Business/Strategic Risk': {
            'definition': 'Risk from poor business decisions',
            'example': 'Failed acquisitions, wrong market entry, obsolete products',
            'mitigation': 'Strategic planning, market research, scenario analysis'
        }
    }
    
    for risk_name, details in risks.items():
        print(f"\n{risk_name}")
        print("-" * 40)
        print(f"Definition: {details['definition']}")
        print(f"Examples: {details['example']}")
        print(f"Mitigation: {details['mitigation']}")


def visualize_var(returns, confidence_level=0.95):
    """
    Visualize VaR on a return distribution.
    """
    if not HAS_MATPLOTLIB:
        print("Matplotlib not available. Skipping visualization.")
        return
    
    var_calc = VaRCalculator(returns, confidence_level)
    var = var_calc.historical_var()
    
    plt.figure(figsize=(12, 6))
    
    # Histogram of returns
    n, bins, patches = plt.hist(returns, bins=50, density=True, alpha=0.7, color='steelblue')
    
    # Color the tail
    for i, patch in enumerate(patches):
        if bins[i] < -var:
            patch.set_facecolor('red')
    
    # VaR line
    plt.axvline(x=-var, color='red', linestyle='--', linewidth=2, 
                label=f'VaR ({confidence_level*100}%): {var*100:.2f}%')
    
    plt.xlabel('Daily Returns')
    plt.ylabel('Frequency')
    plt.title(f'Return Distribution with {confidence_level*100}% VaR')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('var_distribution.png', dpi=150)
    plt.show()
    print("\nVisualization saved as 'var_distribution.png'")


if __name__ == "__main__":
    # Demonstrate banking risks
    demonstrate_banking_risks()
    
    # Generate sample returns
    print("\n" + "=" * 60)
    print("VALUE AT RISK (VaR) CALCULATION")
    print("=" * 60)
    
    returns = generate_sample_returns(num_days=252)
    
    print(f"\nSample Data: {len(returns)} daily returns")
    print(f"Mean daily return: {np.mean(returns)*100:.4f}%")
    print(f"Daily volatility: {np.std(returns)*100:.4f}%")
    print(f"Annualized volatility: {np.std(returns)*np.sqrt(252)*100:.2f}%")
    
    # Calculate VaR
    var_calc = VaRCalculator(returns, confidence_level=0.95)
    results = var_calc.calculate_all(portfolio_value=10000000)
    
    print("\n" + "-" * 40)
    print("VaR Results for $10,000,000 Portfolio")
    print("-" * 40)
    
    for key, value in results.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    
    print("\n" + "-" * 40)
    print("INTERPRETATION")
    print("-" * 40)
    print(f"At {results['confidence_level']} confidence, the maximum expected")
    print(f"daily loss is {results['historical_var_amount']}")
    print(f"\nThis means there is a 5% chance of losing MORE than this amount.")
    
    # Visualize
    print("\n" + "=" * 60)
    print("VISUALIZATION")
    print("=" * 60)
    visualize_var(returns)
