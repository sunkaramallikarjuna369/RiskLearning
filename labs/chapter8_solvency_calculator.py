"""
Chapter 8: Insurance Risk - Solvency & Underwriting Calculator
Financial Risk Masterclass - Paper 20B

This module implements:
1. Solvency Margin Calculator (IRDAI requirements)
2. Underwriting Risk Assessment
3. Combined Ratio Analysis
4. Reinsurance Optimization

Requirements:
    pip install numpy

Usage:
    python chapter8_solvency_calculator.py
"""

import numpy as np
from dataclasses import dataclass
from typing import Dict, List, Optional
from enum import Enum


class InsuranceType(Enum):
    """Types of insurance business."""
    LIFE = "Life Insurance"
    GENERAL = "General Insurance"
    HEALTH = "Health Insurance"


@dataclass
class InsuranceCompany:
    """Represents an insurance company's financial position."""
    name: str
    insurance_type: InsuranceType
    total_assets: float
    total_liabilities: float
    net_premium: float
    claims_incurred: float
    operating_expenses: float
    investment_income: float
    reinsurance_premium: float


class SolvencyCalculator:
    """
    Calculate solvency margins as per IRDAI regulations.
    
    Solvency Ratio = Available Solvency Margin / Required Solvency Margin
    Minimum Required: 150% (1.5)
    """
    
    # IRDAI minimum solvency ratio
    MIN_SOLVENCY_RATIO = 1.50
    
    def calculate_asm(self, company: InsuranceCompany) -> Dict:
        """
        Calculate Available Solvency Margin (ASM).
        
        ASM = Total Assets - Total Liabilities (adjusted)
        """
        # Basic ASM calculation
        asm = company.total_assets - company.total_liabilities
        
        # Adjustments (simplified)
        inadmissible_assets = company.total_assets * 0.05  # 5% inadmissible
        adjusted_asm = asm - inadmissible_assets
        
        return {
            'total_assets': f"${company.total_assets:,.0f}",
            'total_liabilities': f"${company.total_liabilities:,.0f}",
            'basic_asm': f"${asm:,.0f}",
            'inadmissible_assets': f"${inadmissible_assets:,.0f}",
            'adjusted_asm': f"${adjusted_asm:,.0f}"
        }
    
    def calculate_rsm_life(self, 
                          mathematical_reserves: float,
                          sum_at_risk: float) -> Dict:
        """
        Calculate Required Solvency Margin for Life Insurance.
        
        RSM = Higher of:
        1. 4% of Mathematical Reserves + 0.3% of Sum at Risk
        2. 1% of Mathematical Reserves (minimum)
        """
        rsm_formula = (0.04 * mathematical_reserves) + (0.003 * sum_at_risk)
        rsm_minimum = 0.01 * mathematical_reserves
        rsm = max(rsm_formula, rsm_minimum)
        
        return {
            'insurance_type': 'Life Insurance',
            'mathematical_reserves': f"${mathematical_reserves:,.0f}",
            'sum_at_risk': f"${sum_at_risk:,.0f}",
            'rsm_formula': f"${rsm_formula:,.0f}",
            'rsm_minimum': f"${rsm_minimum:,.0f}",
            'required_solvency_margin': f"${rsm:,.0f}"
        }
    
    def calculate_rsm_general(self,
                              net_premium: float,
                              net_claims: float) -> Dict:
        """
        Calculate Required Solvency Margin for General Insurance.
        
        RSM = Higher of:
        1. 20% of Net Premium
        2. 30% of Net Claims
        """
        rsm_premium = 0.20 * net_premium
        rsm_claims = 0.30 * net_claims
        rsm = max(rsm_premium, rsm_claims)
        
        return {
            'insurance_type': 'General Insurance',
            'net_premium': f"${net_premium:,.0f}",
            'net_claims': f"${net_claims:,.0f}",
            'rsm_premium_basis': f"${rsm_premium:,.0f}",
            'rsm_claims_basis': f"${rsm_claims:,.0f}",
            'required_solvency_margin': f"${rsm:,.0f}"
        }
    
    def calculate_solvency_ratio(self, asm: float, rsm: float) -> Dict:
        """
        Calculate Solvency Ratio and compliance status.
        """
        solvency_ratio = asm / rsm if rsm > 0 else float('inf')
        compliant = solvency_ratio >= self.MIN_SOLVENCY_RATIO
        
        # Buffer analysis
        buffer = asm - (rsm * self.MIN_SOLVENCY_RATIO)
        buffer_percentage = ((solvency_ratio / self.MIN_SOLVENCY_RATIO) - 1) * 100
        
        return {
            'available_solvency_margin': f"${asm:,.0f}",
            'required_solvency_margin': f"${rsm:,.0f}",
            'solvency_ratio': f"{solvency_ratio*100:.1f}%",
            'minimum_required': f"{self.MIN_SOLVENCY_RATIO*100:.0f}%",
            'compliant': 'Yes' if compliant else 'No',
            'buffer_amount': f"${buffer:,.0f}",
            'buffer_percentage': f"{buffer_percentage:+.1f}%",
            'status': 'HEALTHY' if solvency_ratio >= 2.0 else 'ADEQUATE' if compliant else 'CRITICAL'
        }


class UnderwritingAnalyzer:
    """
    Analyze underwriting performance and risk.
    """
    
    def calculate_loss_ratio(self, 
                             claims_incurred: float,
                             net_premium_earned: float) -> Dict:
        """
        Calculate Loss Ratio.
        
        Loss Ratio = Claims Incurred / Net Premium Earned
        """
        loss_ratio = claims_incurred / net_premium_earned if net_premium_earned > 0 else 0
        
        return {
            'claims_incurred': f"${claims_incurred:,.0f}",
            'net_premium_earned': f"${net_premium_earned:,.0f}",
            'loss_ratio': f"{loss_ratio*100:.1f}%",
            'assessment': 'Good' if loss_ratio < 0.65 else 'Acceptable' if loss_ratio < 0.75 else 'Poor'
        }
    
    def calculate_expense_ratio(self,
                                operating_expenses: float,
                                net_premium_written: float) -> Dict:
        """
        Calculate Expense Ratio.
        
        Expense Ratio = Operating Expenses / Net Premium Written
        """
        expense_ratio = operating_expenses / net_premium_written if net_premium_written > 0 else 0
        
        return {
            'operating_expenses': f"${operating_expenses:,.0f}",
            'net_premium_written': f"${net_premium_written:,.0f}",
            'expense_ratio': f"{expense_ratio*100:.1f}%",
            'assessment': 'Efficient' if expense_ratio < 0.30 else 'Average' if expense_ratio < 0.40 else 'High'
        }
    
    def calculate_combined_ratio(self,
                                 claims_incurred: float,
                                 operating_expenses: float,
                                 net_premium: float) -> Dict:
        """
        Calculate Combined Ratio.
        
        Combined Ratio = Loss Ratio + Expense Ratio
        < 100% = Underwriting Profit
        > 100% = Underwriting Loss
        """
        loss_ratio = claims_incurred / net_premium if net_premium > 0 else 0
        expense_ratio = operating_expenses / net_premium if net_premium > 0 else 0
        combined_ratio = loss_ratio + expense_ratio
        
        underwriting_result = net_premium - claims_incurred - operating_expenses
        
        return {
            'net_premium': f"${net_premium:,.0f}",
            'claims_incurred': f"${claims_incurred:,.0f}",
            'operating_expenses': f"${operating_expenses:,.0f}",
            'loss_ratio': f"{loss_ratio*100:.1f}%",
            'expense_ratio': f"{expense_ratio*100:.1f}%",
            'combined_ratio': f"{combined_ratio*100:.1f}%",
            'underwriting_result': f"${underwriting_result:,.0f}",
            'profitable': combined_ratio < 1.0,
            'assessment': 'Profitable' if combined_ratio < 0.95 else 'Break-even' if combined_ratio < 1.05 else 'Loss-making'
        }


class ReinsuranceOptimizer:
    """
    Optimize reinsurance arrangements.
    """
    
    def calculate_retention(self,
                            gross_premium: float,
                            reinsurance_premium: float,
                            gross_claims: float,
                            reinsurance_recoveries: float) -> Dict:
        """
        Calculate retention ratios and net position.
        """
        net_premium = gross_premium - reinsurance_premium
        net_claims = gross_claims - reinsurance_recoveries
        
        retention_ratio = net_premium / gross_premium if gross_premium > 0 else 0
        cession_ratio = reinsurance_premium / gross_premium if gross_premium > 0 else 0
        
        gross_loss_ratio = gross_claims / gross_premium if gross_premium > 0 else 0
        net_loss_ratio = net_claims / net_premium if net_premium > 0 else 0
        
        return {
            'gross_premium': f"${gross_premium:,.0f}",
            'reinsurance_premium': f"${reinsurance_premium:,.0f}",
            'net_premium': f"${net_premium:,.0f}",
            'retention_ratio': f"{retention_ratio*100:.1f}%",
            'cession_ratio': f"{cession_ratio*100:.1f}%",
            'gross_claims': f"${gross_claims:,.0f}",
            'reinsurance_recoveries': f"${reinsurance_recoveries:,.0f}",
            'net_claims': f"${net_claims:,.0f}",
            'gross_loss_ratio': f"{gross_loss_ratio*100:.1f}%",
            'net_loss_ratio': f"{net_loss_ratio*100:.1f}%"
        }
    
    def quota_share_analysis(self,
                             gross_premium: float,
                             gross_claims: float,
                             quota_share_percentage: float,
                             commission_rate: float = 0.30) -> Dict:
        """
        Analyze Quota Share reinsurance arrangement.
        
        Quota Share: Fixed percentage of all risks ceded
        """
        ceded_premium = gross_premium * quota_share_percentage
        retained_premium = gross_premium - ceded_premium
        
        ceded_claims = gross_claims * quota_share_percentage
        retained_claims = gross_claims - ceded_claims
        
        commission_received = ceded_premium * commission_rate
        
        net_cost = ceded_premium - commission_received - ceded_claims
        
        return {
            'arrangement': 'Quota Share',
            'quota_share_percentage': f"{quota_share_percentage*100:.0f}%",
            'gross_premium': f"${gross_premium:,.0f}",
            'ceded_premium': f"${ceded_premium:,.0f}",
            'retained_premium': f"${retained_premium:,.0f}",
            'commission_rate': f"{commission_rate*100:.0f}%",
            'commission_received': f"${commission_received:,.0f}",
            'ceded_claims': f"${ceded_claims:,.0f}",
            'net_reinsurance_cost': f"${net_cost:,.0f}",
            'effective_cost_ratio': f"{(net_cost/gross_premium)*100:.2f}%"
        }


def demonstrate_irdai_requirements():
    """
    Demonstrate IRDAI solvency requirements.
    """
    print("=" * 60)
    print("IRDAI SOLVENCY REQUIREMENTS")
    print("=" * 60)
    
    requirements = {
        'Minimum Solvency Ratio': '150% (1.5 times RSM)',
        'Control Level': '150% - Regulatory intervention',
        'Solvency I': 'Factor-based approach',
        'Reporting': 'Quarterly solvency returns',
        'Penalties': 'Restrictions on new business if below minimum'
    }
    
    print("\nKey Requirements:")
    for req, detail in requirements.items():
        print(f"  {req}: {detail}")
    
    print("\nSolvency Margin Components:")
    print("  Life Insurance: 4% of Mathematical Reserves + 0.3% of Sum at Risk")
    print("  General Insurance: Higher of 20% Net Premium or 30% Net Claims")


if __name__ == "__main__":
    # IRDAI Requirements
    demonstrate_irdai_requirements()
    
    # Solvency Calculation Example
    print("\n" + "=" * 60)
    print("SOLVENCY MARGIN CALCULATION")
    print("=" * 60)
    
    calc = SolvencyCalculator()
    
    # Life Insurance Example
    print("\n1. Life Insurance Company:")
    rsm_life = calc.calculate_rsm_life(
        mathematical_reserves=500000000,
        sum_at_risk=2000000000
    )
    for key, value in rsm_life.items():
        print(f"   {key}: {value}")
    
    # General Insurance Example
    print("\n2. General Insurance Company:")
    rsm_general = calc.calculate_rsm_general(
        net_premium=200000000,
        net_claims=120000000
    )
    for key, value in rsm_general.items():
        print(f"   {key}: {value}")
    
    # Solvency Ratio
    print("\n3. Solvency Ratio Analysis:")
    asm = 75000000  # Available Solvency Margin
    rsm = 40000000  # Required Solvency Margin
    
    solvency = calc.calculate_solvency_ratio(asm, rsm)
    for key, value in solvency.items():
        print(f"   {key}: {value}")
    
    # Underwriting Analysis
    print("\n" + "=" * 60)
    print("UNDERWRITING PERFORMANCE ANALYSIS")
    print("=" * 60)
    
    analyzer = UnderwritingAnalyzer()
    
    combined = analyzer.calculate_combined_ratio(
        claims_incurred=65000000,
        operating_expenses=30000000,
        net_premium=100000000
    )
    
    print("\nCombined Ratio Analysis:")
    for key, value in combined.items():
        print(f"   {key}: {value}")
    
    # Reinsurance Analysis
    print("\n" + "=" * 60)
    print("REINSURANCE ANALYSIS")
    print("=" * 60)
    
    optimizer = ReinsuranceOptimizer()
    
    quota_share = optimizer.quota_share_analysis(
        gross_premium=100000000,
        gross_claims=70000000,
        quota_share_percentage=0.40,
        commission_rate=0.32
    )
    
    print("\nQuota Share Arrangement (40% cession):")
    for key, value in quota_share.items():
        print(f"   {key}: {value}")
    
    # Retention Analysis
    print("\nRetention Analysis:")
    retention = optimizer.calculate_retention(
        gross_premium=100000000,
        reinsurance_premium=40000000,
        gross_claims=70000000,
        reinsurance_recoveries=28000000
    )
    for key, value in retention.items():
        print(f"   {key}: {value}")
