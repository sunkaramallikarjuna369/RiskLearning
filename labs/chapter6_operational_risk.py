"""
Chapter 6: Operational Risk - Risk Assessment & Capital Calculator
Financial Risk Masterclass - Paper 20B

This module implements:
1. Operational Risk Event Tracker
2. Basel II Operational Risk Categories
3. Basic Indicator Approach (BIA) Capital Calculator
4. Key Risk Indicators (KRI) Dashboard
5. Barings Bank Case Study Analysis

Requirements:
    pip install numpy

Usage:
    python chapter6_operational_risk.py
"""

import numpy as np
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from datetime import datetime
from enum import Enum


class BaselCategory(Enum):
    """Basel II Operational Risk Event Categories."""
    INTERNAL_FRAUD = "Internal Fraud"
    EXTERNAL_FRAUD = "External Fraud"
    EMPLOYMENT_PRACTICES = "Employment Practices & Workplace Safety"
    CLIENTS_PRODUCTS = "Clients, Products & Business Practices"
    DAMAGE_TO_ASSETS = "Damage to Physical Assets"
    BUSINESS_DISRUPTION = "Business Disruption & System Failures"
    EXECUTION_DELIVERY = "Execution, Delivery & Process Management"


@dataclass
class OperationalRiskEvent:
    """Represents an operational risk event."""
    event_id: str
    date: str
    category: BaselCategory
    description: str
    loss_amount: float
    recovery_amount: float = 0
    root_cause: str = ""
    business_line: str = ""
    
    @property
    def net_loss(self) -> float:
        return self.loss_amount - self.recovery_amount


class OperationalRiskTracker:
    """
    Track and analyze operational risk events.
    """
    
    def __init__(self):
        self.events: List[OperationalRiskEvent] = []
    
    def add_event(self, event: OperationalRiskEvent):
        """Add a risk event."""
        self.events.append(event)
    
    def get_summary_by_category(self) -> Dict:
        """
        Summarize events by Basel category.
        """
        summary = {}
        
        for category in BaselCategory:
            category_events = [e for e in self.events if e.category == category]
            total_loss = sum(e.net_loss for e in category_events)
            
            summary[category.value] = {
                'count': len(category_events),
                'total_loss': f"${total_loss:,.0f}",
                'avg_loss': f"${total_loss/len(category_events):,.0f}" if category_events else "$0"
            }
        
        return summary
    
    def get_top_losses(self, n: int = 5) -> List[Dict]:
        """
        Get top N loss events.
        """
        sorted_events = sorted(self.events, key=lambda x: x.net_loss, reverse=True)
        
        return [{
            'event_id': e.event_id,
            'category': e.category.value,
            'description': e.description[:50] + '...' if len(e.description) > 50 else e.description,
            'net_loss': f"${e.net_loss:,.0f}"
        } for e in sorted_events[:n]]
    
    def calculate_var(self, confidence_level: float = 0.95) -> Dict:
        """
        Calculate operational VaR using historical simulation.
        """
        if not self.events:
            return {'error': 'No events to analyze'}
        
        losses = [e.net_loss for e in self.events]
        
        var = np.percentile(losses, confidence_level * 100)
        expected_loss = np.mean(losses)
        max_loss = max(losses)
        
        return {
            'confidence_level': f"{confidence_level*100:.0f}%",
            'operational_var': f"${var:,.0f}",
            'expected_loss': f"${expected_loss:,.0f}",
            'max_historical_loss': f"${max_loss:,.0f}",
            'total_events': len(self.events)
        }


class CapitalCalculator:
    """
    Calculate Operational Risk Capital using Basel approaches.
    """
    
    # BIA alpha factor
    BIA_ALPHA = 0.15
    
    # Standardized Approach beta factors by business line
    SA_BETA = {
        'corporate_finance': 0.18,
        'trading_sales': 0.18,
        'retail_banking': 0.12,
        'commercial_banking': 0.15,
        'payment_settlement': 0.18,
        'agency_services': 0.15,
        'asset_management': 0.12,
        'retail_brokerage': 0.12
    }
    
    def basic_indicator_approach(self, gross_income: List[float]) -> Dict:
        """
        Calculate capital using Basic Indicator Approach (BIA).
        
        Capital = α × Average Positive Gross Income (3 years)
        α = 15%
        
        Parameters:
        -----------
        gross_income : List[float]
            Gross income for last 3 years
        """
        # Only use positive years
        positive_income = [gi for gi in gross_income if gi > 0]
        
        if not positive_income:
            return {'error': 'No positive gross income years'}
        
        avg_income = sum(positive_income) / len(positive_income)
        capital = self.BIA_ALPHA * avg_income
        
        return {
            'approach': 'Basic Indicator Approach (BIA)',
            'gross_income_years': [f"${gi:,.0f}" for gi in gross_income],
            'positive_years_count': len(positive_income),
            'average_positive_income': f"${avg_income:,.0f}",
            'alpha_factor': f"{self.BIA_ALPHA*100:.0f}%",
            'required_capital': f"${capital:,.0f}"
        }
    
    def standardized_approach(self, business_line_income: Dict[str, List[float]]) -> Dict:
        """
        Calculate capital using Standardized Approach (SA).
        
        Capital = Σ (βi × Average Positive Gross Income for each business line)
        
        Parameters:
        -----------
        business_line_income : Dict[str, List[float]]
            Gross income by business line for last 3 years
        """
        total_capital = 0
        line_details = {}
        
        for line, income in business_line_income.items():
            positive_income = [gi for gi in income if gi > 0]
            
            if positive_income:
                avg_income = sum(positive_income) / len(positive_income)
                beta = self.SA_BETA.get(line, 0.15)
                capital = beta * avg_income
                
                line_details[line] = {
                    'avg_income': f"${avg_income:,.0f}",
                    'beta': f"{beta*100:.0f}%",
                    'capital': f"${capital:,.0f}"
                }
                total_capital += capital
        
        return {
            'approach': 'Standardized Approach (SA)',
            'business_lines': line_details,
            'total_required_capital': f"${total_capital:,.0f}"
        }


class KeyRiskIndicator:
    """
    Key Risk Indicator (KRI) monitoring.
    """
    
    def __init__(self, name: str, threshold_amber: float, threshold_red: float,
                 higher_is_worse: bool = True):
        self.name = name
        self.threshold_amber = threshold_amber
        self.threshold_red = threshold_red
        self.higher_is_worse = higher_is_worse
        self.values: List[Dict] = []
    
    def add_value(self, value: float, date: str):
        """Add a KRI measurement."""
        self.values.append({'date': date, 'value': value})
    
    def get_status(self, value: float) -> str:
        """Get RAG status for a value."""
        if self.higher_is_worse:
            if value >= self.threshold_red:
                return 'RED'
            elif value >= self.threshold_amber:
                return 'AMBER'
            else:
                return 'GREEN'
        else:
            if value <= self.threshold_red:
                return 'RED'
            elif value <= self.threshold_amber:
                return 'AMBER'
            else:
                return 'GREEN'
    
    def get_latest(self) -> Dict:
        """Get latest KRI value and status."""
        if not self.values:
            return {'error': 'No values recorded'}
        
        latest = self.values[-1]
        return {
            'name': self.name,
            'date': latest['date'],
            'value': latest['value'],
            'status': self.get_status(latest['value']),
            'threshold_amber': self.threshold_amber,
            'threshold_red': self.threshold_red
        }


def barings_bank_case_study():
    """
    Analyze the Barings Bank collapse (1995) as an operational risk case study.
    """
    print("=" * 60)
    print("CASE STUDY: BARINGS BANK COLLAPSE (1995)")
    print("=" * 60)
    
    case = {
        'bank': 'Barings Bank',
        'founded': '1762',
        'collapsed': 'February 26, 1995',
        'loss': '$1.4 billion',
        'trader': 'Nick Leeson',
        'location': 'Singapore',
        
        'what_happened': """
Nick Leeson, head of derivatives trading in Singapore, made unauthorized 
speculative trades on Nikkei 225 futures. He hid losses in a secret 
"error account" (88888). When the Kobe earthquake caused markets to fall,
losses spiraled to $1.4 billion, exceeding the bank's capital.""",
        
        'root_causes': [
            'Lack of segregation of duties (Leeson controlled both trading and back office)',
            'Inadequate supervision and oversight from London headquarters',
            'Poor internal controls and audit failures',
            'Failure to investigate unusual margin calls',
            'Culture of trust without verification',
            'Inadequate risk management systems'
        ],
        
        'basel_categories': [
            BaselCategory.INTERNAL_FRAUD.value,
            BaselCategory.EXECUTION_DELIVERY.value,
            BaselCategory.CLIENTS_PRODUCTS.value
        ],
        
        'lessons_learned': [
            'Segregation of duties is critical',
            'Independent risk management function needed',
            'Regular reconciliation and audit',
            'Investigate anomalies immediately',
            'Position limits and monitoring',
            'Whistleblower mechanisms'
        ]
    }
    
    print(f"\nBank: {case['bank']} (Founded {case['founded']})")
    print(f"Collapse Date: {case['collapsed']}")
    print(f"Total Loss: {case['loss']}")
    print(f"Key Person: {case['trader']}")
    
    print("\n" + "-" * 40)
    print("WHAT HAPPENED")
    print("-" * 40)
    print(case['what_happened'])
    
    print("\n" + "-" * 40)
    print("ROOT CAUSES (Operational Risk Failures)")
    print("-" * 40)
    for i, cause in enumerate(case['root_causes'], 1):
        print(f"{i}. {cause}")
    
    print("\n" + "-" * 40)
    print("BASEL II CATEGORIES")
    print("-" * 40)
    for category in case['basel_categories']:
        print(f"• {category}")
    
    print("\n" + "-" * 40)
    print("LESSONS LEARNED")
    print("-" * 40)
    for i, lesson in enumerate(case['lessons_learned'], 1):
        print(f"{i}. {lesson}")
    
    return case


def demonstrate_kris():
    """
    Demonstrate Key Risk Indicators dashboard.
    """
    print("\n" + "=" * 60)
    print("KEY RISK INDICATORS (KRI) DASHBOARD")
    print("=" * 60)
    
    kris = [
        KeyRiskIndicator("System Downtime (hours/month)", 4, 8, True),
        KeyRiskIndicator("Failed Transactions (%)", 1, 3, True),
        KeyRiskIndicator("Staff Turnover (%)", 15, 25, True),
        KeyRiskIndicator("Audit Findings (count)", 5, 10, True),
        KeyRiskIndicator("Customer Complaints (per 1000)", 10, 20, True),
    ]
    
    # Add sample values
    sample_values = [3.5, 1.5, 18, 7, 12]
    
    print("\nCurrent KRI Status:")
    print("-" * 60)
    print(f"{'KRI Name':<35} {'Value':>10} {'Status':>10}")
    print("-" * 60)
    
    for kri, value in zip(kris, sample_values):
        kri.add_value(value, "2024-01")
        latest = kri.get_latest()
        status_color = {'GREEN': '🟢', 'AMBER': '🟡', 'RED': '🔴'}
        print(f"{latest['name']:<35} {latest['value']:>10.1f} {status_color.get(latest['status'], '')} {latest['status']:>6}")


if __name__ == "__main__":
    # Case Study
    barings_bank_case_study()
    
    # Operational Risk Tracker
    print("\n" + "=" * 60)
    print("OPERATIONAL RISK EVENT TRACKING")
    print("=" * 60)
    
    tracker = OperationalRiskTracker()
    
    # Add sample events
    events = [
        OperationalRiskEvent("OR001", "2024-01-15", BaselCategory.INTERNAL_FRAUD,
                            "Unauthorized trading by employee", 500000, 50000),
        OperationalRiskEvent("OR002", "2024-02-20", BaselCategory.EXTERNAL_FRAUD,
                            "Phishing attack on customer accounts", 250000, 100000),
        OperationalRiskEvent("OR003", "2024-03-10", BaselCategory.BUSINESS_DISRUPTION,
                            "Core banking system outage", 800000, 0),
        OperationalRiskEvent("OR004", "2024-04-05", BaselCategory.EXECUTION_DELIVERY,
                            "Settlement failure on large trade", 150000, 75000),
        OperationalRiskEvent("OR005", "2024-05-15", BaselCategory.CLIENTS_PRODUCTS,
                            "Mis-selling of investment products", 1200000, 200000),
    ]
    
    for event in events:
        tracker.add_event(event)
    
    print("\nTop Loss Events:")
    for event in tracker.get_top_losses():
        print(f"  {event['event_id']}: {event['net_loss']} - {event['description']}")
    
    print("\nOperational VaR:")
    var_result = tracker.calculate_var()
    for key, value in var_result.items():
        print(f"  {key}: {value}")
    
    # Capital Calculation
    print("\n" + "=" * 60)
    print("OPERATIONAL RISK CAPITAL CALCULATION")
    print("=" * 60)
    
    calculator = CapitalCalculator()
    
    # BIA Example
    gross_income = [50000000, 55000000, 48000000]  # 3 years
    bia_result = calculator.basic_indicator_approach(gross_income)
    
    print("\nBasic Indicator Approach:")
    print(f"  Gross Income (3 years): {', '.join(bia_result['gross_income_years'])}")
    print(f"  Average Positive Income: {bia_result['average_positive_income']}")
    print(f"  Alpha Factor: {bia_result['alpha_factor']}")
    print(f"  Required Capital: {bia_result['required_capital']}")
    
    # KRI Dashboard
    demonstrate_kris()
