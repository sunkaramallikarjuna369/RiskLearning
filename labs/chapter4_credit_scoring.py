"""
Chapter 4: Credit Risk & NPAs - Credit Scoring System
Financial Risk Masterclass - Paper 20B

This module implements:
1. The 5 C's of Credit Analysis
2. Credit Scoring Model
3. NPA Classification (90-day rule)
4. Provisioning Calculator

Requirements:
    pip install numpy

Usage:
    python chapter4_credit_scoring.py
"""

import numpy as np
from dataclasses import dataclass
from typing import Dict, List, Optional
from datetime import datetime, timedelta


@dataclass
class Borrower:
    """Represents a loan borrower."""
    name: str
    annual_income: float
    existing_debt: float
    years_employed: int
    credit_history_years: int
    collateral_value: float
    loan_amount: float
    loan_purpose: str
    payment_history_score: int  # 0-100


class CreditScorer:
    """
    Credit scoring system based on the 5 C's of Credit.
    
    The 5 C's:
    1. Character - Willingness to repay (credit history)
    2. Capacity - Ability to repay (income vs debt)
    3. Capital - Net worth and savings
    4. Collateral - Security for the loan
    5. Conditions - Economic and loan conditions
    """
    
    def __init__(self):
        self.weights = {
            'character': 0.25,
            'capacity': 0.30,
            'capital': 0.15,
            'collateral': 0.20,
            'conditions': 0.10
        }
    
    def score_character(self, borrower: Borrower) -> Dict:
        """
        Score based on credit history and payment behavior.
        """
        # Payment history (0-100) contributes 60%
        payment_score = borrower.payment_history_score * 0.6
        
        # Credit history length contributes 40%
        history_score = min(40, borrower.credit_history_years * 5)
        
        total_score = payment_score + history_score
        
        return {
            'score': round(total_score, 1),
            'payment_history': borrower.payment_history_score,
            'credit_history_years': borrower.credit_history_years,
            'assessment': 'Good' if total_score >= 70 else 'Fair' if total_score >= 50 else 'Poor'
        }
    
    def score_capacity(self, borrower: Borrower) -> Dict:
        """
        Score based on debt-to-income ratio and employment stability.
        """
        # Debt-to-Income Ratio
        monthly_income = borrower.annual_income / 12
        estimated_monthly_payment = borrower.loan_amount * 0.01  # Rough estimate
        total_monthly_debt = (borrower.existing_debt / 12) + estimated_monthly_payment
        dti_ratio = total_monthly_debt / monthly_income
        
        # DTI Score (lower is better)
        if dti_ratio < 0.30:
            dti_score = 50
        elif dti_ratio < 0.40:
            dti_score = 35
        elif dti_ratio < 0.50:
            dti_score = 20
        else:
            dti_score = 5
        
        # Employment stability score
        employment_score = min(50, borrower.years_employed * 10)
        
        total_score = dti_score + employment_score
        
        return {
            'score': round(total_score, 1),
            'dti_ratio': f"{dti_ratio*100:.1f}%",
            'years_employed': borrower.years_employed,
            'assessment': 'Strong' if total_score >= 70 else 'Adequate' if total_score >= 50 else 'Weak'
        }
    
    def score_capital(self, borrower: Borrower) -> Dict:
        """
        Score based on net worth and down payment capability.
        """
        # Net worth ratio (assets vs loan)
        net_worth = borrower.collateral_value - borrower.existing_debt
        net_worth_ratio = net_worth / borrower.loan_amount
        
        if net_worth_ratio > 2:
            score = 100
        elif net_worth_ratio > 1:
            score = 75
        elif net_worth_ratio > 0.5:
            score = 50
        else:
            score = 25
        
        return {
            'score': round(score, 1),
            'net_worth': f"${net_worth:,.0f}",
            'net_worth_ratio': f"{net_worth_ratio:.2f}x",
            'assessment': 'Strong' if score >= 70 else 'Adequate' if score >= 50 else 'Limited'
        }
    
    def score_collateral(self, borrower: Borrower) -> Dict:
        """
        Score based on collateral coverage.
        """
        ltv_ratio = borrower.loan_amount / borrower.collateral_value
        
        if ltv_ratio < 0.60:
            score = 100
        elif ltv_ratio < 0.75:
            score = 80
        elif ltv_ratio < 0.90:
            score = 60
        elif ltv_ratio < 1.0:
            score = 40
        else:
            score = 20
        
        return {
            'score': round(score, 1),
            'collateral_value': f"${borrower.collateral_value:,.0f}",
            'ltv_ratio': f"{ltv_ratio*100:.1f}%",
            'assessment': 'Excellent' if score >= 80 else 'Good' if score >= 60 else 'Marginal'
        }
    
    def score_conditions(self, borrower: Borrower, 
                         economic_outlook: str = 'stable') -> Dict:
        """
        Score based on economic conditions and loan purpose.
        """
        # Economic outlook score
        outlook_scores = {'positive': 40, 'stable': 30, 'negative': 15}
        outlook_score = outlook_scores.get(economic_outlook, 30)
        
        # Loan purpose score
        purpose_scores = {
            'home_purchase': 60,
            'business_expansion': 50,
            'education': 55,
            'debt_consolidation': 40,
            'personal': 30
        }
        purpose_score = purpose_scores.get(borrower.loan_purpose, 35)
        
        total_score = outlook_score + purpose_score
        
        return {
            'score': round(total_score, 1),
            'economic_outlook': economic_outlook,
            'loan_purpose': borrower.loan_purpose,
            'assessment': 'Favorable' if total_score >= 70 else 'Neutral' if total_score >= 50 else 'Unfavorable'
        }
    
    def calculate_credit_score(self, borrower: Borrower, 
                                economic_outlook: str = 'stable') -> Dict:
        """
        Calculate overall credit score using the 5 C's.
        """
        character = self.score_character(borrower)
        capacity = self.score_capacity(borrower)
        capital = self.score_capital(borrower)
        collateral = self.score_collateral(borrower)
        conditions = self.score_conditions(borrower, economic_outlook)
        
        # Weighted score
        weighted_score = (
            character['score'] * self.weights['character'] +
            capacity['score'] * self.weights['capacity'] +
            capital['score'] * self.weights['capital'] +
            collateral['score'] * self.weights['collateral'] +
            conditions['score'] * self.weights['conditions']
        )
        
        # Credit decision
        if weighted_score >= 75:
            decision = 'APPROVE'
            risk_grade = 'A'
        elif weighted_score >= 60:
            decision = 'APPROVE WITH CONDITIONS'
            risk_grade = 'B'
        elif weighted_score >= 45:
            decision = 'REVIEW REQUIRED'
            risk_grade = 'C'
        else:
            decision = 'DECLINE'
            risk_grade = 'D'
        
        return {
            'borrower': borrower.name,
            'loan_amount': f"${borrower.loan_amount:,.0f}",
            'overall_score': round(weighted_score, 1),
            'risk_grade': risk_grade,
            'decision': decision,
            'component_scores': {
                'character': character,
                'capacity': capacity,
                'capital': capital,
                'collateral': collateral,
                'conditions': conditions
            }
        }


class NPAClassifier:
    """
    Non-Performing Asset (NPA) Classification System.
    
    Based on RBI guidelines:
    - Standard: Regular payments
    - Sub-standard: Overdue 90+ days (NPA)
    - Doubtful: NPA for 12+ months
    - Loss: Uncollectible
    """
    
    CLASSIFICATIONS = {
        'standard': {'days_overdue': 0, 'provision_rate': 0.004},  # 0.4%
        'sub_standard': {'days_overdue': 90, 'provision_rate': 0.15},  # 15%
        'doubtful_1': {'days_overdue': 455, 'provision_rate': 0.25},  # 25% (1 year)
        'doubtful_2': {'days_overdue': 820, 'provision_rate': 0.40},  # 40% (2 years)
        'doubtful_3': {'days_overdue': 1185, 'provision_rate': 0.50},  # 50% (3 years)
        'loss': {'days_overdue': float('inf'), 'provision_rate': 1.00}  # 100%
    }
    
    def classify_loan(self, days_overdue: int, 
                      collateral_coverage: float = 0) -> Dict:
        """
        Classify a loan based on days overdue.
        
        Parameters:
        -----------
        days_overdue : int
            Number of days payment is overdue
        collateral_coverage : float
            Collateral value as ratio of outstanding (0-1)
        
        Returns:
        --------
        Dict : Classification and provisioning details
        """
        if days_overdue < 90:
            classification = 'standard'
            is_npa = False
        elif days_overdue < 455:
            classification = 'sub_standard'
            is_npa = True
        elif days_overdue < 820:
            classification = 'doubtful_1'
            is_npa = True
        elif days_overdue < 1185:
            classification = 'doubtful_2'
            is_npa = True
        else:
            classification = 'doubtful_3'
            is_npa = True
        
        provision_rate = self.CLASSIFICATIONS[classification]['provision_rate']
        
        # Adjust for collateral (secured portion has lower provision)
        if collateral_coverage > 0 and is_npa:
            secured_provision = provision_rate * 0.5  # 50% reduction for secured
            unsecured_provision = provision_rate
            effective_provision = (
                collateral_coverage * secured_provision +
                (1 - collateral_coverage) * unsecured_provision
            )
        else:
            effective_provision = provision_rate
        
        return {
            'days_overdue': days_overdue,
            'classification': classification.upper().replace('_', ' '),
            'is_npa': is_npa,
            'base_provision_rate': f"{provision_rate*100:.1f}%",
            'effective_provision_rate': f"{effective_provision*100:.1f}%",
            'collateral_coverage': f"{collateral_coverage*100:.0f}%"
        }
    
    def calculate_provisions(self, loan_portfolio: List[Dict]) -> Dict:
        """
        Calculate total provisions for a loan portfolio.
        
        Parameters:
        -----------
        loan_portfolio : List[Dict]
            List of loans with 'outstanding', 'days_overdue', 'collateral_coverage'
        
        Returns:
        --------
        Dict : Portfolio provisioning summary
        """
        total_outstanding = 0
        total_provisions = 0
        npa_count = 0
        npa_amount = 0
        
        classifications = {}
        
        for loan in loan_portfolio:
            outstanding = loan['outstanding']
            classification = self.classify_loan(
                loan['days_overdue'],
                loan.get('collateral_coverage', 0)
            )
            
            provision_rate = float(classification['effective_provision_rate'].rstrip('%')) / 100
            provision_amount = outstanding * provision_rate
            
            total_outstanding += outstanding
            total_provisions += provision_amount
            
            if classification['is_npa']:
                npa_count += 1
                npa_amount += outstanding
            
            # Track by classification
            class_name = classification['classification']
            if class_name not in classifications:
                classifications[class_name] = {'count': 0, 'amount': 0, 'provisions': 0}
            classifications[class_name]['count'] += 1
            classifications[class_name]['amount'] += outstanding
            classifications[class_name]['provisions'] += provision_amount
        
        return {
            'total_loans': len(loan_portfolio),
            'total_outstanding': f"${total_outstanding:,.0f}",
            'total_provisions': f"${total_provisions:,.0f}",
            'provision_coverage_ratio': f"{(total_provisions/total_outstanding)*100:.2f}%",
            'npa_count': npa_count,
            'npa_amount': f"${npa_amount:,.0f}",
            'gross_npa_ratio': f"{(npa_amount/total_outstanding)*100:.2f}%",
            'net_npa_ratio': f"{((npa_amount-total_provisions)/total_outstanding)*100:.2f}%",
            'by_classification': classifications
        }


def demonstrate_5cs():
    """
    Demonstrate the 5 C's of Credit analysis.
    """
    print("=" * 60)
    print("THE 5 C's OF CREDIT ANALYSIS")
    print("=" * 60)
    
    cs = {
        'CHARACTER': 'Willingness to repay - credit history, payment behavior',
        'CAPACITY': 'Ability to repay - income, employment, debt-to-income ratio',
        'CAPITAL': 'Net worth - savings, investments, down payment',
        'COLLATERAL': 'Security - assets pledged against the loan',
        'CONDITIONS': 'Economic environment and loan purpose'
    }
    
    for c, description in cs.items():
        print(f"\n{c}")
        print(f"  {description}")


if __name__ == "__main__":
    # Demonstrate 5 C's
    demonstrate_5cs()
    
    # Credit scoring example
    print("\n" + "=" * 60)
    print("CREDIT SCORING EXAMPLE")
    print("=" * 60)
    
    borrower = Borrower(
        name="John Smith",
        annual_income=120000,
        existing_debt=25000,
        years_employed=5,
        credit_history_years=8,
        collateral_value=350000,
        loan_amount=250000,
        loan_purpose="home_purchase",
        payment_history_score=85
    )
    
    scorer = CreditScorer()
    result = scorer.calculate_credit_score(borrower)
    
    print(f"\nBorrower: {result['borrower']}")
    print(f"Loan Amount: {result['loan_amount']}")
    print(f"\nOverall Credit Score: {result['overall_score']}/100")
    print(f"Risk Grade: {result['risk_grade']}")
    print(f"Decision: {result['decision']}")
    
    print("\nComponent Scores:")
    for component, details in result['component_scores'].items():
        print(f"  {component.upper()}: {details['score']}/100 - {details['assessment']}")
    
    # NPA Classification example
    print("\n" + "=" * 60)
    print("NPA CLASSIFICATION & PROVISIONING")
    print("=" * 60)
    
    classifier = NPAClassifier()
    
    # Sample loan portfolio
    portfolio = [
        {'outstanding': 1000000, 'days_overdue': 0, 'collateral_coverage': 0.8},
        {'outstanding': 500000, 'days_overdue': 45, 'collateral_coverage': 0.6},
        {'outstanding': 750000, 'days_overdue': 120, 'collateral_coverage': 0.5},
        {'outstanding': 300000, 'days_overdue': 500, 'collateral_coverage': 0.3},
        {'outstanding': 200000, 'days_overdue': 900, 'collateral_coverage': 0.0},
    ]
    
    print("\nIndividual Loan Classifications:")
    for i, loan in enumerate(portfolio, 1):
        classification = classifier.classify_loan(
            loan['days_overdue'],
            loan['collateral_coverage']
        )
        print(f"\nLoan {i}: ${loan['outstanding']:,}")
        print(f"  Days Overdue: {classification['days_overdue']}")
        print(f"  Classification: {classification['classification']}")
        print(f"  Is NPA: {'Yes' if classification['is_npa'] else 'No'}")
        print(f"  Provision Rate: {classification['effective_provision_rate']}")
    
    # Portfolio summary
    print("\n" + "-" * 40)
    print("PORTFOLIO SUMMARY")
    print("-" * 40)
    
    summary = classifier.calculate_provisions(portfolio)
    print(f"\nTotal Loans: {summary['total_loans']}")
    print(f"Total Outstanding: {summary['total_outstanding']}")
    print(f"Total Provisions: {summary['total_provisions']}")
    print(f"Provision Coverage: {summary['provision_coverage_ratio']}")
    print(f"\nNPA Count: {summary['npa_count']}")
    print(f"NPA Amount: {summary['npa_amount']}")
    print(f"Gross NPA Ratio: {summary['gross_npa_ratio']}")
    print(f"Net NPA Ratio: {summary['net_npa_ratio']}")
