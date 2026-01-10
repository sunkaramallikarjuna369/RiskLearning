"""
Chapter 5: Interest Rate & Liquidity Risk - Gap Analysis
Financial Risk Masterclass - Paper 20B

This module implements:
1. Gap Analysis for Interest Rate Risk
2. Duration Gap Analysis
3. LCR (Liquidity Coverage Ratio) Calculator
4. NSFR (Net Stable Funding Ratio) Calculator

Requirements:
    pip install numpy

Usage:
    python chapter5_gap_analysis.py
"""

import numpy as np
from dataclasses import dataclass
from typing import List, Dict


@dataclass
class AssetLiability:
    """Represents an asset or liability with maturity bucket."""
    name: str
    amount: float
    rate: float  # Interest rate
    maturity_bucket: str  # e.g., '0-30 days', '31-90 days', etc.
    is_asset: bool
    is_rate_sensitive: bool = True


class GapAnalyzer:
    """
    Gap Analysis for Interest Rate Risk Management.
    
    Gap = Rate Sensitive Assets (RSA) - Rate Sensitive Liabilities (RSL)
    
    Positive Gap: Assets reprice faster -> benefit from rising rates
    Negative Gap: Liabilities reprice faster -> benefit from falling rates
    """
    
    MATURITY_BUCKETS = [
        '0-30 days',
        '31-90 days',
        '91-180 days',
        '181-365 days',
        '1-3 years',
        '3-5 years',
        'Over 5 years'
    ]
    
    def __init__(self):
        self.items: List[AssetLiability] = []
    
    def add_item(self, item: AssetLiability):
        """Add an asset or liability."""
        self.items.append(item)
    
    def calculate_gap(self) -> Dict:
        """
        Calculate gap for each maturity bucket.
        """
        results = {}
        
        for bucket in self.MATURITY_BUCKETS:
            rsa = sum(item.amount for item in self.items 
                     if item.is_asset and item.is_rate_sensitive 
                     and item.maturity_bucket == bucket)
            
            rsl = sum(item.amount for item in self.items 
                     if not item.is_asset and item.is_rate_sensitive 
                     and item.maturity_bucket == bucket)
            
            gap = rsa - rsl
            gap_ratio = gap / rsa if rsa > 0 else 0
            
            results[bucket] = {
                'rsa': rsa,
                'rsl': rsl,
                'gap': gap,
                'gap_ratio': gap_ratio,
                'position': 'Asset Sensitive' if gap > 0 else 'Liability Sensitive' if gap < 0 else 'Matched'
            }
        
        return results
    
    def calculate_cumulative_gap(self) -> Dict:
        """
        Calculate cumulative gap across buckets.
        """
        gap_results = self.calculate_gap()
        cumulative = 0
        cumulative_results = {}
        
        for bucket in self.MATURITY_BUCKETS:
            cumulative += gap_results[bucket]['gap']
            cumulative_results[bucket] = {
                'periodic_gap': gap_results[bucket]['gap'],
                'cumulative_gap': cumulative
            }
        
        return cumulative_results
    
    def interest_rate_sensitivity(self, rate_change: float = 0.01) -> Dict:
        """
        Calculate impact of interest rate change on Net Interest Income.
        
        Parameters:
        -----------
        rate_change : float
            Interest rate change (e.g., 0.01 = 1%)
        
        Returns:
        --------
        Dict : Impact analysis
        """
        gap_results = self.calculate_gap()
        total_impact = 0
        bucket_impacts = {}
        
        # Time weights for each bucket (average time to repricing)
        time_weights = {
            '0-30 days': 1/24,  # ~2 weeks
            '31-90 days': 1/6,  # ~2 months
            '91-180 days': 0.375,  # ~4.5 months
            '181-365 days': 0.75,  # ~9 months
            '1-3 years': 2,
            '3-5 years': 4,
            'Over 5 years': 7
        }
        
        for bucket in self.MATURITY_BUCKETS:
            gap = gap_results[bucket]['gap']
            time_weight = time_weights[bucket]
            impact = gap * rate_change * time_weight
            
            bucket_impacts[bucket] = {
                'gap': f"${gap:,.0f}",
                'impact': f"${impact:,.0f}"
            }
            total_impact += impact
        
        return {
            'rate_change': f"{rate_change*100:.2f}%",
            'total_nii_impact': f"${total_impact:,.0f}",
            'bucket_impacts': bucket_impacts,
            'recommendation': 'Reduce asset sensitivity' if total_impact > 0 else 'Reduce liability sensitivity'
        }


class LiquidityRatioCalculator:
    """
    Calculate Basel III Liquidity Ratios: LCR and NSFR.
    """
    
    # HQLA Categories and haircuts
    HQLA_HAIRCUTS = {
        'level1': 0.00,  # Cash, central bank reserves
        'level2a': 0.15,  # Government bonds
        'level2b': 0.50   # Corporate bonds, equities
    }
    
    # Outflow rates for different liability types
    OUTFLOW_RATES = {
        'retail_stable': 0.05,
        'retail_less_stable': 0.10,
        'wholesale_operational': 0.25,
        'wholesale_non_operational': 0.40,
        'secured_funding': 0.00,
        'other_outflows': 1.00
    }
    
    # Inflow rates
    INFLOW_RATES = {
        'retail': 0.50,
        'wholesale': 0.50,
        'secured_lending': 0.00
    }
    
    def calculate_lcr(self, hqla: Dict, outflows: Dict, inflows: Dict) -> Dict:
        """
        Calculate Liquidity Coverage Ratio.
        
        LCR = HQLA / Net Cash Outflows (30 days)
        Minimum requirement: 100%
        
        Parameters:
        -----------
        hqla : Dict
            High Quality Liquid Assets by level
        outflows : Dict
            Expected outflows by type
        inflows : Dict
            Expected inflows by type
        """
        # Calculate HQLA after haircuts
        total_hqla = 0
        hqla_details = {}
        
        for level, amount in hqla.items():
            haircut = self.HQLA_HAIRCUTS.get(level, 0)
            adjusted = amount * (1 - haircut)
            hqla_details[level] = {
                'gross': f"${amount:,.0f}",
                'haircut': f"{haircut*100:.0f}%",
                'adjusted': f"${adjusted:,.0f}"
            }
            total_hqla += adjusted
        
        # Calculate outflows
        total_outflows = 0
        outflow_details = {}
        
        for outflow_type, amount in outflows.items():
            rate = self.OUTFLOW_RATES.get(outflow_type, 1.0)
            weighted = amount * rate
            outflow_details[outflow_type] = {
                'amount': f"${amount:,.0f}",
                'rate': f"{rate*100:.0f}%",
                'weighted': f"${weighted:,.0f}"
            }
            total_outflows += weighted
        
        # Calculate inflows (capped at 75% of outflows)
        total_inflows = 0
        inflow_details = {}
        
        for inflow_type, amount in inflows.items():
            rate = self.INFLOW_RATES.get(inflow_type, 0.5)
            weighted = amount * rate
            inflow_details[inflow_type] = {
                'amount': f"${amount:,.0f}",
                'rate': f"{rate*100:.0f}%",
                'weighted': f"${weighted:,.0f}"
            }
            total_inflows += weighted
        
        # Cap inflows at 75% of outflows
        capped_inflows = min(total_inflows, total_outflows * 0.75)
        
        # Net outflows
        net_outflows = total_outflows - capped_inflows
        
        # LCR
        lcr = (total_hqla / net_outflows * 100) if net_outflows > 0 else float('inf')
        
        return {
            'total_hqla': f"${total_hqla:,.0f}",
            'total_outflows': f"${total_outflows:,.0f}",
            'total_inflows': f"${total_inflows:,.0f}",
            'capped_inflows': f"${capped_inflows:,.0f}",
            'net_outflows': f"${net_outflows:,.0f}",
            'lcr': f"{lcr:.1f}%",
            'compliant': lcr >= 100,
            'hqla_details': hqla_details,
            'outflow_details': outflow_details,
            'inflow_details': inflow_details
        }
    
    def calculate_nsfr(self, asf: Dict, rsf: Dict) -> Dict:
        """
        Calculate Net Stable Funding Ratio.
        
        NSFR = Available Stable Funding / Required Stable Funding
        Minimum requirement: 100%
        
        Parameters:
        -----------
        asf : Dict
            Available Stable Funding sources with ASF factors
        rsf : Dict
            Required Stable Funding for assets with RSF factors
        """
        # ASF factors
        asf_factors = {
            'capital': 1.00,
            'retail_deposits_stable': 0.95,
            'retail_deposits_less_stable': 0.90,
            'wholesale_funding_1yr': 1.00,
            'wholesale_funding_6m_1yr': 0.50,
            'wholesale_funding_less_6m': 0.00
        }
        
        # RSF factors
        rsf_factors = {
            'cash': 0.00,
            'unencumbered_securities': 0.05,
            'corporate_bonds': 0.50,
            'retail_loans_1yr': 0.85,
            'other_loans': 1.00
        }
        
        total_asf = 0
        asf_details = {}
        
        for source, amount in asf.items():
            factor = asf_factors.get(source, 0.5)
            weighted = amount * factor
            asf_details[source] = {
                'amount': f"${amount:,.0f}",
                'factor': f"{factor*100:.0f}%",
                'weighted': f"${weighted:,.0f}"
            }
            total_asf += weighted
        
        total_rsf = 0
        rsf_details = {}
        
        for asset, amount in rsf.items():
            factor = rsf_factors.get(asset, 1.0)
            weighted = amount * factor
            rsf_details[asset] = {
                'amount': f"${amount:,.0f}",
                'factor': f"{factor*100:.0f}%",
                'weighted': f"${weighted:,.0f}"
            }
            total_rsf += weighted
        
        nsfr = (total_asf / total_rsf * 100) if total_rsf > 0 else float('inf')
        
        return {
            'total_asf': f"${total_asf:,.0f}",
            'total_rsf': f"${total_rsf:,.0f}",
            'nsfr': f"{nsfr:.1f}%",
            'compliant': nsfr >= 100,
            'asf_details': asf_details,
            'rsf_details': rsf_details
        }


def demonstrate_gap_analysis():
    """
    Demonstrate gap analysis with sample data.
    """
    print("=" * 60)
    print("GAP ANALYSIS FOR INTEREST RATE RISK")
    print("=" * 60)
    
    analyzer = GapAnalyzer()
    
    # Add sample assets
    assets = [
        AssetLiability("Treasury Bills", 50000000, 0.04, "0-30 days", True),
        AssetLiability("Commercial Loans", 80000000, 0.06, "31-90 days", True),
        AssetLiability("Mortgages", 150000000, 0.05, "1-3 years", True),
        AssetLiability("Fixed Rate Bonds", 100000000, 0.045, "3-5 years", True),
    ]
    
    # Add sample liabilities
    liabilities = [
        AssetLiability("Demand Deposits", 60000000, 0.01, "0-30 days", False),
        AssetLiability("Savings Deposits", 70000000, 0.02, "31-90 days", False),
        AssetLiability("Term Deposits", 120000000, 0.035, "181-365 days", False),
        AssetLiability("Bonds Issued", 80000000, 0.04, "3-5 years", False),
    ]
    
    for item in assets + liabilities:
        analyzer.add_item(item)
    
    # Calculate gaps
    gap_results = analyzer.calculate_gap()
    
    print("\nGap Analysis by Maturity Bucket:")
    print("-" * 60)
    print(f"{'Bucket':<15} {'RSA':>12} {'RSL':>12} {'Gap':>12} {'Position':<20}")
    print("-" * 60)
    
    for bucket, data in gap_results.items():
        if data['rsa'] > 0 or data['rsl'] > 0:
            print(f"{bucket:<15} ${data['rsa']/1e6:>10.1f}M ${data['rsl']/1e6:>10.1f}M ${data['gap']/1e6:>10.1f}M {data['position']:<20}")
    
    # Interest rate sensitivity
    print("\n" + "=" * 60)
    print("INTEREST RATE SENSITIVITY ANALYSIS")
    print("=" * 60)
    
    sensitivity = analyzer.interest_rate_sensitivity(0.01)
    print(f"\nIf rates increase by {sensitivity['rate_change']}:")
    print(f"Impact on Net Interest Income: {sensitivity['total_nii_impact']}")
    print(f"Recommendation: {sensitivity['recommendation']}")


if __name__ == "__main__":
    # Gap Analysis
    demonstrate_gap_analysis()
    
    # LCR Calculation
    print("\n" + "=" * 60)
    print("LIQUIDITY COVERAGE RATIO (LCR)")
    print("=" * 60)
    
    calculator = LiquidityRatioCalculator()
    
    hqla = {
        'level1': 50000000,  # Cash and reserves
        'level2a': 30000000,  # Government bonds
        'level2b': 20000000   # Corporate bonds
    }
    
    outflows = {
        'retail_stable': 100000000,
        'retail_less_stable': 50000000,
        'wholesale_operational': 80000000,
        'wholesale_non_operational': 40000000
    }
    
    inflows = {
        'retail': 30000000,
        'wholesale': 50000000
    }
    
    lcr_result = calculator.calculate_lcr(hqla, outflows, inflows)
    
    print(f"\nTotal HQLA: {lcr_result['total_hqla']}")
    print(f"Total Outflows: {lcr_result['total_outflows']}")
    print(f"Capped Inflows: {lcr_result['capped_inflows']}")
    print(f"Net Outflows: {lcr_result['net_outflows']}")
    print(f"\nLCR: {lcr_result['lcr']}")
    print(f"Compliant (>=100%): {'Yes' if lcr_result['compliant'] else 'No'}")
    
    # NSFR Calculation
    print("\n" + "=" * 60)
    print("NET STABLE FUNDING RATIO (NSFR)")
    print("=" * 60)
    
    asf = {
        'capital': 50000000,
        'retail_deposits_stable': 100000000,
        'retail_deposits_less_stable': 80000000,
        'wholesale_funding_1yr': 60000000
    }
    
    rsf = {
        'cash': 20000000,
        'unencumbered_securities': 50000000,
        'corporate_bonds': 80000000,
        'retail_loans_1yr': 150000000
    }
    
    nsfr_result = calculator.calculate_nsfr(asf, rsf)
    
    print(f"\nTotal ASF: {nsfr_result['total_asf']}")
    print(f"Total RSF: {nsfr_result['total_rsf']}")
    print(f"\nNSFR: {nsfr_result['nsfr']}")
    print(f"Compliant (>=100%): {'Yes' if nsfr_result['compliant'] else 'No'}")
