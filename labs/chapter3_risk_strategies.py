"""
Chapter 3: Risk Management Strategies
Financial Risk Masterclass - Paper 20B

This module implements the 6 risk management strategies:
1. Risk Avoidance
2. Risk Diversification
3. Risk Transfer
4. Risk Retention
5. Risk Sharing
6. Loss Control

Requirements:
    pip install numpy

Usage:
    python chapter3_risk_strategies.py
"""

import numpy as np
from dataclasses import dataclass
from typing import List, Dict, Tuple


@dataclass
class Risk:
    """Represents a risk with its characteristics."""
    name: str
    probability: float  # 0-1
    impact: float  # monetary impact
    controllable: bool = True
    transferable: bool = True
    
    @property
    def expected_loss(self) -> float:
        return self.probability * self.impact
    
    @property
    def risk_score(self) -> float:
        """Risk score on 1-10 scale."""
        return min(10, (self.probability * 10) * (self.impact / 100000))


class RiskStrategyOptimizer:
    """
    Analyzes risks and recommends optimal management strategies.
    """
    
    STRATEGIES = {
        'avoidance': {
            'description': 'Eliminate the risk entirely by not engaging in the activity',
            'best_for': 'High probability, high impact, controllable risks',
            'cost': 'Opportunity cost of foregone activity'
        },
        'diversification': {
            'description': 'Spread risk across multiple assets or activities',
            'best_for': 'Investment and portfolio risks',
            'cost': 'Management complexity, potential lower returns'
        },
        'transfer': {
            'description': 'Shift risk to another party (insurance, hedging)',
            'best_for': 'Low probability, high impact risks',
            'cost': 'Premium payments, counterparty risk'
        },
        'retention': {
            'description': 'Accept and budget for the risk',
            'best_for': 'Low probability, low impact risks',
            'cost': 'Potential losses, reserve requirements'
        },
        'sharing': {
            'description': 'Distribute risk among multiple parties',
            'best_for': 'Large projects, joint ventures',
            'cost': 'Shared profits, coordination costs'
        },
        'loss_control': {
            'description': 'Reduce probability or impact through controls',
            'best_for': 'Operational risks, controllable risks',
            'cost': 'Implementation and monitoring costs'
        }
    }
    
    def __init__(self):
        self.risks: List[Risk] = []
    
    def add_risk(self, risk: Risk):
        """Add a risk to the portfolio."""
        self.risks.append(risk)
    
    def recommend_strategy(self, risk: Risk) -> Tuple[str, str]:
        """
        Recommend the best strategy for a given risk.
        
        Returns:
        --------
        Tuple[str, str] : (strategy_name, reasoning)
        """
        # Decision tree for strategy selection
        if risk.probability > 0.5 and risk.impact > 100000:
            if risk.controllable:
                return ('avoidance', 
                        'High probability and high impact - avoid if possible')
            else:
                return ('transfer', 
                        'High risk but not controllable - transfer to insurer')
        
        elif risk.probability < 0.1 and risk.impact > 500000:
            if risk.transferable:
                return ('transfer', 
                        'Low probability but catastrophic impact - ideal for insurance')
            else:
                return ('sharing', 
                        'Cannot transfer - share with partners')
        
        elif risk.probability < 0.2 and risk.impact < 50000:
            return ('retention', 
                    'Low probability and low impact - retain and budget')
        
        elif risk.controllable:
            return ('loss_control', 
                    'Controllable risk - implement controls to reduce')
        
        else:
            return ('diversification', 
                    'Spread exposure across multiple areas')
    
    def analyze_portfolio(self) -> Dict:
        """
        Analyze all risks and provide recommendations.
        """
        results = {
            'total_expected_loss': 0,
            'risk_count': len(self.risks),
            'recommendations': []
        }
        
        for risk in self.risks:
            strategy, reasoning = self.recommend_strategy(risk)
            results['total_expected_loss'] += risk.expected_loss
            results['recommendations'].append({
                'risk': risk.name,
                'probability': f"{risk.probability*100:.1f}%",
                'impact': f"${risk.impact:,.0f}",
                'expected_loss': f"${risk.expected_loss:,.0f}",
                'recommended_strategy': strategy,
                'reasoning': reasoning
            })
        
        results['total_expected_loss'] = f"${results['total_expected_loss']:,.0f}"
        return results


def calculate_diversification_benefit(correlations: np.ndarray, 
                                       volatilities: np.ndarray,
                                       weights: np.ndarray) -> Dict:
    """
    Calculate the diversification benefit of a portfolio.
    
    Parameters:
    -----------
    correlations : np.ndarray
        Correlation matrix between assets
    volatilities : np.ndarray
        Individual asset volatilities
    weights : np.ndarray
        Portfolio weights
    
    Returns:
    --------
    Dict : Diversification analysis
    """
    # Covariance matrix
    cov_matrix = np.outer(volatilities, volatilities) * correlations
    
    # Portfolio variance
    portfolio_variance = weights @ cov_matrix @ weights
    portfolio_volatility = np.sqrt(portfolio_variance)
    
    # Weighted average volatility (no diversification)
    weighted_avg_vol = np.sum(weights * volatilities)
    
    # Diversification benefit
    diversification_benefit = weighted_avg_vol - portfolio_volatility
    diversification_ratio = portfolio_volatility / weighted_avg_vol
    
    return {
        'portfolio_volatility': f"{portfolio_volatility*100:.2f}%",
        'weighted_avg_volatility': f"{weighted_avg_vol*100:.2f}%",
        'diversification_benefit': f"{diversification_benefit*100:.2f}%",
        'diversification_ratio': f"{diversification_ratio:.2f}",
        'risk_reduction': f"{(1-diversification_ratio)*100:.1f}%"
    }


def insurance_premium_calculator(sum_insured: float,
                                  loss_probability: float,
                                  admin_cost_ratio: float = 0.15,
                                  profit_margin: float = 0.10) -> Dict:
    """
    Calculate insurance premium using expected loss method.
    
    Parameters:
    -----------
    sum_insured : float
        Maximum coverage amount
    loss_probability : float
        Probability of claim
    admin_cost_ratio : float
        Administrative costs as ratio of premium
    profit_margin : float
        Insurer's profit margin
    
    Returns:
    --------
    Dict : Premium breakdown
    """
    # Pure premium (expected loss)
    pure_premium = sum_insured * loss_probability
    
    # Gross premium with loadings
    loading_factor = 1 / (1 - admin_cost_ratio - profit_margin)
    gross_premium = pure_premium * loading_factor
    
    return {
        'sum_insured': f"${sum_insured:,.0f}",
        'loss_probability': f"{loss_probability*100:.2f}%",
        'pure_premium': f"${pure_premium:,.0f}",
        'admin_costs': f"${gross_premium * admin_cost_ratio:,.0f}",
        'profit_margin': f"${gross_premium * profit_margin:,.0f}",
        'gross_premium': f"${gross_premium:,.0f}",
        'premium_rate': f"{(gross_premium/sum_insured)*100:.2f}%"
    }


def demonstrate_strategies():
    """
    Demonstrate all 6 risk management strategies with examples.
    """
    print("=" * 60)
    print("THE 6 RISK MANAGEMENT STRATEGIES")
    print("=" * 60)
    
    optimizer = RiskStrategyOptimizer()
    
    for strategy, details in optimizer.STRATEGIES.items():
        print(f"\n{strategy.upper().replace('_', ' ')}")
        print("-" * 40)
        print(f"Description: {details['description']}")
        print(f"Best for: {details['best_for']}")
        print(f"Cost: {details['cost']}")


def run_scenario_analysis():
    """
    Run scenario analysis for different risk situations.
    """
    print("\n" + "=" * 60)
    print("SCENARIO ANALYSIS")
    print("=" * 60)
    
    optimizer = RiskStrategyOptimizer()
    
    # Add sample risks
    risks = [
        Risk("Cyber Attack", 0.15, 500000, controllable=True, transferable=True),
        Risk("Natural Disaster", 0.02, 2000000, controllable=False, transferable=True),
        Risk("Employee Fraud", 0.05, 100000, controllable=True, transferable=True),
        Risk("Market Downturn", 0.30, 300000, controllable=False, transferable=False),
        Risk("Equipment Failure", 0.10, 50000, controllable=True, transferable=True),
    ]
    
    for risk in risks:
        optimizer.add_risk(risk)
    
    results = optimizer.analyze_portfolio()
    
    print(f"\nTotal Risks Analyzed: {results['risk_count']}")
    print(f"Total Expected Loss: {results['total_expected_loss']}")
    print("\n" + "-" * 60)
    print("RECOMMENDATIONS")
    print("-" * 60)
    
    for rec in results['recommendations']:
        print(f"\n{rec['risk']}")
        print(f"  Probability: {rec['probability']}, Impact: {rec['impact']}")
        print(f"  Expected Loss: {rec['expected_loss']}")
        print(f"  Strategy: {rec['recommended_strategy'].upper()}")
        print(f"  Reasoning: {rec['reasoning']}")


if __name__ == "__main__":
    # Demonstrate strategies
    demonstrate_strategies()
    
    # Run scenario analysis
    run_scenario_analysis()
    
    # Diversification example
    print("\n" + "=" * 60)
    print("DIVERSIFICATION BENEFIT CALCULATION")
    print("=" * 60)
    
    # 3-asset portfolio
    correlations = np.array([
        [1.0, 0.3, 0.1],
        [0.3, 1.0, 0.2],
        [0.1, 0.2, 1.0]
    ])
    volatilities = np.array([0.20, 0.15, 0.25])  # 20%, 15%, 25%
    weights = np.array([0.4, 0.35, 0.25])  # 40%, 35%, 25%
    
    div_results = calculate_diversification_benefit(correlations, volatilities, weights)
    
    print("\nPortfolio: 40% Asset A, 35% Asset B, 25% Asset C")
    print(f"Individual volatilities: 20%, 15%, 25%")
    print(f"\nResults:")
    for key, value in div_results.items():
        print(f"  {key.replace('_', ' ').title()}: {value}")
    
    # Insurance premium example
    print("\n" + "=" * 60)
    print("INSURANCE PREMIUM CALCULATION (Risk Transfer)")
    print("=" * 60)
    
    premium = insurance_premium_calculator(
        sum_insured=1000000,
        loss_probability=0.02
    )
    
    print("\nProperty Insurance Example:")
    for key, value in premium.items():
        print(f"  {key.replace('_', ' ').title()}: {value}")
