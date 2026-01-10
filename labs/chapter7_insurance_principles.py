"""
Chapter 7: Insurance Principles - Premium Calculator & Claim Analyzer
Financial Risk Masterclass - Paper 20B

This module implements:
1. The 7 Principles of Insurance
2. Premium Calculation Methods
3. Claim Settlement Calculator
4. Indemnity Principle Demonstrator

Requirements:
    pip install numpy

Usage:
    python chapter7_insurance_principles.py
"""

import numpy as np
from dataclasses import dataclass
from typing import Dict, List, Optional
from enum import Enum


class InsurancePrinciple(Enum):
    """The 7 Principles of Insurance."""
    UTMOST_GOOD_FAITH = "Utmost Good Faith (Uberrimae Fidei)"
    INSURABLE_INTEREST = "Insurable Interest"
    INDEMNITY = "Indemnity"
    SUBROGATION = "Subrogation"
    CONTRIBUTION = "Contribution"
    PROXIMATE_CAUSE = "Proximate Cause"
    LOSS_MINIMIZATION = "Loss Minimization"


@dataclass
class InsurancePolicy:
    """Represents an insurance policy."""
    policy_number: str
    insured_name: str
    sum_insured: float
    premium: float
    deductible: float
    policy_type: str
    start_date: str
    end_date: str
    covered_perils: List[str]


@dataclass
class Claim:
    """Represents an insurance claim."""
    claim_id: str
    policy_number: str
    loss_date: str
    loss_amount: float
    cause_of_loss: str
    salvage_value: float = 0
    third_party_recovery: float = 0


class PremiumCalculator:
    """
    Calculate insurance premiums using various methods.
    """
    
    def __init__(self):
        self.base_rates = {
            'fire': 0.002,  # 0.2% of sum insured
            'theft': 0.003,
            'flood': 0.005,
            'earthquake': 0.004,
            'motor': 0.025,
            'health': 0.03,
            'life': 0.01
        }
    
    def pure_premium_method(self, 
                            expected_claims: float,
                            num_policies: int,
                            sum_insured: float) -> Dict:
        """
        Calculate premium using Pure Premium Method.
        
        Pure Premium = Expected Claims / Number of Exposure Units
        Gross Premium = Pure Premium + Loading
        """
        pure_premium = expected_claims / num_policies
        
        # Loadings
        expense_loading = pure_premium * 0.20  # 20% for expenses
        profit_loading = pure_premium * 0.10   # 10% profit margin
        contingency_loading = pure_premium * 0.05  # 5% contingency
        
        gross_premium = pure_premium + expense_loading + profit_loading + contingency_loading
        premium_rate = (gross_premium / sum_insured) * 100
        
        return {
            'method': 'Pure Premium Method',
            'expected_claims': f"${expected_claims:,.0f}",
            'num_policies': num_policies,
            'pure_premium': f"${pure_premium:,.2f}",
            'expense_loading': f"${expense_loading:,.2f}",
            'profit_loading': f"${profit_loading:,.2f}",
            'contingency_loading': f"${contingency_loading:,.2f}",
            'gross_premium': f"${gross_premium:,.2f}",
            'premium_rate': f"{premium_rate:.3f}%"
        }
    
    def loss_ratio_method(self,
                          current_premium: float,
                          actual_loss_ratio: float,
                          target_loss_ratio: float = 0.65) -> Dict:
        """
        Calculate premium adjustment using Loss Ratio Method.
        
        Rate Change = (Actual Loss Ratio / Target Loss Ratio) - 1
        """
        rate_change = (actual_loss_ratio / target_loss_ratio) - 1
        new_premium = current_premium * (1 + rate_change)
        
        return {
            'method': 'Loss Ratio Method',
            'current_premium': f"${current_premium:,.2f}",
            'actual_loss_ratio': f"{actual_loss_ratio*100:.1f}%",
            'target_loss_ratio': f"{target_loss_ratio*100:.1f}%",
            'rate_change': f"{rate_change*100:+.1f}%",
            'new_premium': f"${new_premium:,.2f}",
            'recommendation': 'Increase premium' if rate_change > 0 else 'Decrease premium'
        }
    
    def experience_rating(self,
                          manual_premium: float,
                          actual_losses: float,
                          expected_losses: float,
                          credibility_factor: float = 0.5) -> Dict:
        """
        Calculate premium using Experience Rating.
        
        Mod Factor = Z × (Actual/Expected) + (1-Z) × 1.0
        where Z = credibility factor
        """
        loss_ratio = actual_losses / expected_losses
        mod_factor = credibility_factor * loss_ratio + (1 - credibility_factor) * 1.0
        experience_premium = manual_premium * mod_factor
        
        return {
            'method': 'Experience Rating',
            'manual_premium': f"${manual_premium:,.2f}",
            'actual_losses': f"${actual_losses:,.0f}",
            'expected_losses': f"${expected_losses:,.0f}",
            'loss_ratio': f"{loss_ratio:.2f}",
            'credibility_factor': f"{credibility_factor:.2f}",
            'modification_factor': f"{mod_factor:.3f}",
            'experience_premium': f"${experience_premium:,.2f}",
            'discount_or_surcharge': f"{(mod_factor-1)*100:+.1f}%"
        }
    
    def calculate_motor_premium(self,
                                vehicle_value: float,
                                vehicle_age: int,
                                driver_age: int,
                                claims_history: int,
                                coverage_type: str = 'comprehensive') -> Dict:
        """
        Calculate motor insurance premium with various factors.
        """
        # Base rate
        base_rate = 0.03 if coverage_type == 'comprehensive' else 0.015
        base_premium = vehicle_value * base_rate
        
        # Depreciation factor (IDV)
        depreciation_rates = {0: 0, 1: 0.15, 2: 0.20, 3: 0.30, 4: 0.40, 5: 0.50}
        depreciation = depreciation_rates.get(min(vehicle_age, 5), 0.50)
        idv = vehicle_value * (1 - depreciation)
        
        # Age factor
        if driver_age < 25:
            age_factor = 1.25
        elif driver_age > 65:
            age_factor = 1.15
        else:
            age_factor = 1.0
        
        # No Claim Bonus (NCB)
        ncb_rates = {0: 0, 1: 0.20, 2: 0.25, 3: 0.35, 4: 0.45, 5: 0.50}
        ncb = ncb_rates.get(min(5 - claims_history, 5), 0)
        
        # Calculate final premium
        adjusted_premium = base_premium * age_factor
        ncb_discount = adjusted_premium * ncb
        final_premium = adjusted_premium - ncb_discount
        
        return {
            'vehicle_value': f"${vehicle_value:,.0f}",
            'idv': f"${idv:,.0f}",
            'coverage_type': coverage_type,
            'base_premium': f"${base_premium:,.2f}",
            'age_factor': f"{age_factor:.2f}",
            'ncb_discount': f"{ncb*100:.0f}%",
            'ncb_amount': f"${ncb_discount:,.2f}",
            'final_premium': f"${final_premium:,.2f}"
        }


class ClaimSettlementCalculator:
    """
    Calculate claim settlements applying insurance principles.
    """
    
    def apply_indemnity(self, 
                        loss_amount: float,
                        sum_insured: float,
                        market_value: float,
                        deductible: float = 0) -> Dict:
        """
        Apply Principle of Indemnity.
        
        Indemnity = Restore to pre-loss position, not profit from loss
        Settlement = MIN(Loss, Sum Insured, Market Value) - Deductible
        """
        # Maximum payable is the lesser of loss, sum insured, or market value
        max_payable = min(loss_amount, sum_insured, market_value)
        settlement = max(0, max_payable - deductible)
        
        return {
            'principle': 'Indemnity',
            'loss_amount': f"${loss_amount:,.0f}",
            'sum_insured': f"${sum_insured:,.0f}",
            'market_value': f"${market_value:,.0f}",
            'deductible': f"${deductible:,.0f}",
            'max_payable': f"${max_payable:,.0f}",
            'settlement_amount': f"${settlement:,.0f}",
            'explanation': 'Insured restored to pre-loss position, no profit'
        }
    
    def apply_average_clause(self,
                             loss_amount: float,
                             sum_insured: float,
                             actual_value: float) -> Dict:
        """
        Apply Average Clause (Under-insurance penalty).
        
        If Sum Insured < Actual Value:
        Settlement = Loss × (Sum Insured / Actual Value)
        """
        if sum_insured >= actual_value:
            # Fully insured
            settlement = min(loss_amount, sum_insured)
            under_insured = False
        else:
            # Under-insured - apply average
            settlement = loss_amount * (sum_insured / actual_value)
            under_insured = True
        
        return {
            'principle': 'Average Clause',
            'loss_amount': f"${loss_amount:,.0f}",
            'sum_insured': f"${sum_insured:,.0f}",
            'actual_value': f"${actual_value:,.0f}",
            'under_insured': under_insured,
            'insurance_ratio': f"{(sum_insured/actual_value)*100:.1f}%",
            'settlement_amount': f"${settlement:,.0f}",
            'shortfall': f"${loss_amount - settlement:,.0f}" if under_insured else "$0"
        }
    
    def apply_contribution(self,
                           loss_amount: float,
                           policies: List[Dict]) -> Dict:
        """
        Apply Principle of Contribution (Multiple Insurance).
        
        Each insurer pays proportionally based on sum insured.
        """
        total_sum_insured = sum(p['sum_insured'] for p in policies)
        
        contributions = []
        for policy in policies:
            proportion = policy['sum_insured'] / total_sum_insured
            contribution = min(loss_amount * proportion, policy['sum_insured'])
            contributions.append({
                'insurer': policy['insurer'],
                'sum_insured': f"${policy['sum_insured']:,.0f}",
                'proportion': f"{proportion*100:.1f}%",
                'contribution': f"${contribution:,.0f}"
            })
        
        total_contribution = sum(float(c['contribution'].replace('$', '').replace(',', '')) 
                                 for c in contributions)
        
        return {
            'principle': 'Contribution',
            'loss_amount': f"${loss_amount:,.0f}",
            'total_sum_insured': f"${total_sum_insured:,.0f}",
            'num_policies': len(policies),
            'contributions': contributions,
            'total_settlement': f"${total_contribution:,.0f}",
            'explanation': 'Loss shared proportionally among insurers'
        }
    
    def apply_subrogation(self,
                          claim_paid: float,
                          recovery_from_third_party: float) -> Dict:
        """
        Apply Principle of Subrogation.
        
        Insurer's right to recover from third party after paying claim.
        """
        net_cost_to_insurer = claim_paid - recovery_from_third_party
        recovery_ratio = (recovery_from_third_party / claim_paid) * 100 if claim_paid > 0 else 0
        
        return {
            'principle': 'Subrogation',
            'claim_paid': f"${claim_paid:,.0f}",
            'recovery_from_third_party': f"${recovery_from_third_party:,.0f}",
            'net_cost_to_insurer': f"${net_cost_to_insurer:,.0f}",
            'recovery_ratio': f"{recovery_ratio:.1f}%",
            'explanation': 'Insurer recovers from negligent third party'
        }


def demonstrate_principles():
    """
    Demonstrate all 7 principles of insurance.
    """
    print("=" * 60)
    print("THE 7 PRINCIPLES OF INSURANCE")
    print("=" * 60)
    
    principles = {
        InsurancePrinciple.UTMOST_GOOD_FAITH: {
            'description': 'Both parties must disclose all material facts honestly',
            'example': 'Applicant must disclose pre-existing health conditions',
            'breach_consequence': 'Policy may be voided'
        },
        InsurancePrinciple.INSURABLE_INTEREST: {
            'description': 'Insured must suffer financial loss if event occurs',
            'example': 'You can insure your own car, not your neighbor\'s',
            'breach_consequence': 'Contract is void ab initio'
        },
        InsurancePrinciple.INDEMNITY: {
            'description': 'Restore insured to pre-loss position, no profit',
            'example': 'If car worth $20K is totaled, pay $20K not $30K',
            'breach_consequence': 'Excess payment recovered'
        },
        InsurancePrinciple.SUBROGATION: {
            'description': 'Insurer\'s right to recover from third party',
            'example': 'After paying claim, insurer sues negligent driver',
            'breach_consequence': 'Insurer loses recovery rights'
        },
        InsurancePrinciple.CONTRIBUTION: {
            'description': 'Multiple insurers share loss proportionally',
            'example': 'Two fire policies share a claim 50-50',
            'breach_consequence': 'One insurer bears full burden'
        },
        InsurancePrinciple.PROXIMATE_CAUSE: {
            'description': 'Loss must be caused by insured peril',
            'example': 'Fire policy pays for fire damage, not flood',
            'breach_consequence': 'Claim denied'
        },
        InsurancePrinciple.LOSS_MINIMIZATION: {
            'description': 'Insured must take steps to minimize loss',
            'example': 'Call fire department, don\'t let fire spread',
            'breach_consequence': 'Claim may be reduced'
        }
    }
    
    for principle, details in principles.items():
        print(f"\n{principle.value}")
        print("-" * 40)
        print(f"Description: {details['description']}")
        print(f"Example: {details['example']}")
        print(f"If Breached: {details['breach_consequence']}")


if __name__ == "__main__":
    # Demonstrate principles
    demonstrate_principles()
    
    # Premium Calculation
    print("\n" + "=" * 60)
    print("PREMIUM CALCULATION EXAMPLES")
    print("=" * 60)
    
    calculator = PremiumCalculator()
    
    # Pure Premium Method
    print("\n1. Pure Premium Method:")
    result = calculator.pure_premium_method(
        expected_claims=5000000,
        num_policies=10000,
        sum_insured=100000
    )
    for key, value in result.items():
        print(f"   {key}: {value}")
    
    # Loss Ratio Method
    print("\n2. Loss Ratio Method:")
    result = calculator.loss_ratio_method(
        current_premium=1000,
        actual_loss_ratio=0.75,
        target_loss_ratio=0.65
    )
    for key, value in result.items():
        print(f"   {key}: {value}")
    
    # Motor Premium
    print("\n3. Motor Insurance Premium:")
    result = calculator.calculate_motor_premium(
        vehicle_value=30000,
        vehicle_age=2,
        driver_age=35,
        claims_history=0,
        coverage_type='comprehensive'
    )
    for key, value in result.items():
        print(f"   {key}: {value}")
    
    # Claim Settlement
    print("\n" + "=" * 60)
    print("CLAIM SETTLEMENT EXAMPLES")
    print("=" * 60)
    
    settlement_calc = ClaimSettlementCalculator()
    
    # Indemnity
    print("\n1. Indemnity Principle:")
    result = settlement_calc.apply_indemnity(
        loss_amount=50000,
        sum_insured=100000,
        market_value=45000,
        deductible=1000
    )
    for key, value in result.items():
        print(f"   {key}: {value}")
    
    # Average Clause
    print("\n2. Average Clause (Under-insurance):")
    result = settlement_calc.apply_average_clause(
        loss_amount=40000,
        sum_insured=60000,
        actual_value=100000
    )
    for key, value in result.items():
        print(f"   {key}: {value}")
    
    # Contribution
    print("\n3. Contribution (Multiple Insurance):")
    policies = [
        {'insurer': 'Insurer A', 'sum_insured': 100000},
        {'insurer': 'Insurer B', 'sum_insured': 50000}
    ]
    result = settlement_calc.apply_contribution(
        loss_amount=60000,
        policies=policies
    )
    print(f"   Loss Amount: {result['loss_amount']}")
    print(f"   Contributions:")
    for contrib in result['contributions']:
        print(f"      {contrib['insurer']}: {contrib['contribution']} ({contrib['proportion']})")
