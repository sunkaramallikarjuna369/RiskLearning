"""
Script to generate Excel templates for Financial Risk Masterclass
Run this script to create all Excel templates in the labs folder.
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference, PieChart


def create_header_style():
    """Create consistent header styling."""
    return {
        'font': Font(bold=True, color='FFFFFF', size=11),
        'fill': PatternFill(start_color='1a1a2e', end_color='1a1a2e', fill_type='solid'),
        'alignment': Alignment(horizontal='center', vertical='center'),
        'border': Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
    }


def apply_header_style(cell):
    """Apply header style to a cell."""
    style = create_header_style()
    cell.font = style['font']
    cell.fill = style['fill']
    cell.alignment = style['alignment']
    cell.border = style['border']


def create_risk_assessment_template():
    """Create Chapter 1: Risk Assessment Template."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Risk Assessment"
    
    # Title
    ws['A1'] = "RISK ASSESSMENT TEMPLATE"
    ws['A1'].font = Font(bold=True, size=16, color='1a1a2e')
    ws.merge_cells('A1:G1')
    
    # Headers
    headers = ['Risk ID', 'Risk Description', 'Category', 'Probability (1-5)', 
               'Impact (1-5)', 'Risk Score', 'Mitigation Strategy']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        apply_header_style(cell)
        ws.column_dimensions[get_column_letter(col)].width = 18
    
    # Sample data
    sample_risks = [
        ['R001', 'Market volatility', 'Market Risk', 3, 4, '=D4*E4', 'Hedging'],
        ['R002', 'Loan defaults', 'Credit Risk', 4, 5, '=D5*E5', 'Diversification'],
        ['R003', 'System failure', 'Operational Risk', 2, 4, '=D6*E6', 'BCP'],
        ['R004', 'Regulatory changes', 'Compliance Risk', 3, 3, '=D7*E7', 'Monitoring'],
        ['R005', 'Liquidity shortage', 'Liquidity Risk', 2, 5, '=D8*E8', 'Reserves'],
    ]
    
    for row_idx, risk in enumerate(sample_risks, 4):
        for col_idx, value in enumerate(risk, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Risk Matrix section
    ws['I3'] = "RISK MATRIX"
    ws['I3'].font = Font(bold=True, size=14)
    
    # Matrix headers
    ws['J4'] = "Impact →"
    ws['I5'] = "Probability ↓"
    
    for i, val in enumerate([1, 2, 3, 4, 5], 1):
        ws.cell(row=4, column=10+i, value=val)
        ws.cell(row=5+i, column=9, value=val)
    
    # Color coding for risk matrix
    low_fill = PatternFill(start_color='90EE90', end_color='90EE90', fill_type='solid')
    med_fill = PatternFill(start_color='FFFF00', end_color='FFFF00', fill_type='solid')
    high_fill = PatternFill(start_color='FF6347', end_color='FF6347', fill_type='solid')
    
    for prob in range(1, 6):
        for impact in range(1, 6):
            score = prob * impact
            cell = ws.cell(row=5+prob, column=10+impact, value=score)
            if score <= 6:
                cell.fill = low_fill
            elif score <= 12:
                cell.fill = med_fill
            else:
                cell.fill = high_fill
    
    wb.save('/home/ubuntu/repos/RiskLearning/labs/chapter1_risk_assessment.xlsx')
    print("Created: chapter1_risk_assessment.xlsx")


def create_var_calculator_template():
    """Create Chapter 2: VaR Calculator Template."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "VaR Calculator"
    
    # Title
    ws['A1'] = "VALUE AT RISK (VaR) CALCULATOR"
    ws['A1'].font = Font(bold=True, size=16, color='1a1a2e')
    ws.merge_cells('A1:E1')
    
    # Input section
    ws['A3'] = "INPUT PARAMETERS"
    ws['A3'].font = Font(bold=True, size=12)
    
    inputs = [
        ('Portfolio Value ($)', 10000000),
        ('Confidence Level (%)', 95),
        ('Time Horizon (days)', 1),
        ('Annual Volatility (%)', 20),
    ]
    
    for row, (label, value) in enumerate(inputs, 4):
        ws.cell(row=row, column=1, value=label)
        ws.cell(row=row, column=2, value=value)
    
    # Calculations
    ws['A9'] = "CALCULATIONS"
    ws['A9'].font = Font(bold=True, size=12)
    
    ws['A10'] = "Daily Volatility (%)"
    ws['B10'] = "=B7/SQRT(252)"
    
    ws['A11'] = "Z-Score (95%)"
    ws['B11'] = 1.645
    
    ws['A12'] = "VaR ($)"
    ws['B12'] = "=B4*B10/100*B11*SQRT(B6)"
    
    ws['A13'] = "VaR (%)"
    ws['B13'] = "=B12/B4*100"
    
    # Historical returns section
    ws['D3'] = "HISTORICAL RETURNS"
    ws['D3'].font = Font(bold=True, size=12)
    
    headers = ['Day', 'Return (%)']
    for col, header in enumerate(headers, 4):
        cell = ws.cell(row=4, column=col, value=header)
        apply_header_style(cell)
    
    # Sample returns
    import random
    random.seed(42)
    for i in range(1, 21):
        ws.cell(row=4+i, column=4, value=i)
        ws.cell(row=4+i, column=5, value=round(random.gauss(0.05, 1.2), 2))
    
    ws.column_dimensions['A'].width = 22
    ws.column_dimensions['B'].width = 15
    
    wb.save('/home/ubuntu/repos/RiskLearning/labs/chapter2_var_calculator.xlsx')
    print("Created: chapter2_var_calculator.xlsx")


def create_strategy_comparison_template():
    """Create Chapter 3: Risk Strategy Comparison Template."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Strategy Comparison"
    
    # Title
    ws['A1'] = "RISK MANAGEMENT STRATEGY COMPARISON"
    ws['A1'].font = Font(bold=True, size=16, color='1a1a2e')
    ws.merge_cells('A1:F1')
    
    # Headers
    headers = ['Strategy', 'Description', 'Cost', 'Effectiveness', 'Best For', 'Score']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        apply_header_style(cell)
        ws.column_dimensions[get_column_letter(col)].width = 20
    
    # Strategies
    strategies = [
        ['Avoidance', 'Eliminate risk entirely', 'High (opportunity cost)', 'Very High', 'High impact risks', 9],
        ['Diversification', 'Spread across assets', 'Medium', 'High', 'Investment risks', 8],
        ['Transfer', 'Insurance/hedging', 'Premium cost', 'High', 'Catastrophic risks', 8],
        ['Retention', 'Accept and budget', 'Low', 'Low', 'Low impact risks', 5],
        ['Sharing', 'Partner arrangements', 'Medium', 'Medium', 'Large projects', 6],
        ['Loss Control', 'Reduce probability', 'Medium', 'Medium-High', 'Operational risks', 7],
    ]
    
    for row_idx, strategy in enumerate(strategies, 4):
        for col_idx, value in enumerate(strategy, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Decision matrix
    ws['A12'] = "DECISION MATRIX"
    ws['A12'].font = Font(bold=True, size=12)
    
    ws['A13'] = "Risk Characteristics"
    ws['B13'] = "Recommended Strategy"
    
    decisions = [
        ('High probability, High impact', 'Avoidance'),
        ('Low probability, High impact', 'Transfer (Insurance)'),
        ('High probability, Low impact', 'Loss Control'),
        ('Low probability, Low impact', 'Retention'),
    ]
    
    for row, (char, strat) in enumerate(decisions, 14):
        ws.cell(row=row, column=1, value=char)
        ws.cell(row=row, column=2, value=strat)
    
    wb.save('/home/ubuntu/repos/RiskLearning/labs/chapter3_strategy_comparison.xlsx')
    print("Created: chapter3_strategy_comparison.xlsx")


def create_credit_scoring_template():
    """Create Chapter 4: Credit Scoring Template."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Credit Scoring"
    
    # Title
    ws['A1'] = "CREDIT SCORING WORKSHEET (5 C's)"
    ws['A1'].font = Font(bold=True, size=16, color='1a1a2e')
    ws.merge_cells('A1:D1')
    
    # Borrower Info
    ws['A3'] = "BORROWER INFORMATION"
    ws['A3'].font = Font(bold=True, size=12)
    
    info = [
        ('Borrower Name', 'John Smith'),
        ('Loan Amount ($)', 250000),
        ('Annual Income ($)', 120000),
        ('Existing Debt ($)', 25000),
        ('Years Employed', 5),
        ('Credit History (years)', 8),
        ('Collateral Value ($)', 350000),
    ]
    
    for row, (label, value) in enumerate(info, 4):
        ws.cell(row=row, column=1, value=label)
        ws.cell(row=row, column=2, value=value)
    
    # 5 C's Scoring
    ws['A12'] = "5 C's CREDIT ANALYSIS"
    ws['A12'].font = Font(bold=True, size=12)
    
    headers = ['Factor', 'Weight', 'Score (0-100)', 'Weighted Score']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=13, column=col, value=header)
        apply_header_style(cell)
    
    factors = [
        ('Character', 0.25, 85),
        ('Capacity', 0.30, 75),
        ('Capital', 0.15, 70),
        ('Collateral', 0.20, 80),
        ('Conditions', 0.10, 70),
    ]
    
    for row, (factor, weight, score) in enumerate(factors, 14):
        ws.cell(row=row, column=1, value=factor)
        ws.cell(row=row, column=2, value=weight)
        ws.cell(row=row, column=3, value=score)
        ws.cell(row=row, column=4, value=f"=B{row}*C{row}")
    
    ws['A19'] = "TOTAL SCORE"
    ws['A19'].font = Font(bold=True)
    ws['D19'] = "=SUM(D14:D18)"
    
    # Decision
    ws['A21'] = "CREDIT DECISION"
    ws['A21'].font = Font(bold=True, size=12)
    ws['B21'] = '=IF(D19>=75,"APPROVE",IF(D19>=60,"APPROVE WITH CONDITIONS",IF(D19>=45,"REVIEW REQUIRED","DECLINE")))'
    
    # NPA Classification
    ws['F3'] = "NPA CLASSIFICATION"
    ws['F3'].font = Font(bold=True, size=12)
    
    npa_headers = ['Days Overdue', 'Classification', 'Provision Rate']
    for col, header in enumerate(npa_headers, 6):
        cell = ws.cell(row=4, column=col, value=header)
        apply_header_style(cell)
    
    npa_data = [
        ('0-89', 'Standard', '0.4%'),
        ('90-365', 'Sub-standard', '15%'),
        ('366-730', 'Doubtful 1', '25%'),
        ('731-1095', 'Doubtful 2', '40%'),
        ('>1095', 'Doubtful 3', '50%'),
        ('Uncollectible', 'Loss', '100%'),
    ]
    
    for row, (days, classification, rate) in enumerate(npa_data, 5):
        ws.cell(row=row, column=6, value=days)
        ws.cell(row=row, column=7, value=classification)
        ws.cell(row=row, column=8, value=rate)
    
    ws.column_dimensions['A'].width = 22
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['F'].width = 15
    ws.column_dimensions['G'].width = 15
    
    wb.save('/home/ubuntu/repos/RiskLearning/labs/chapter4_credit_scoring.xlsx')
    print("Created: chapter4_credit_scoring.xlsx")


def create_gap_analysis_template():
    """Create Chapter 5: Gap Analysis Template."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Gap Analysis"
    
    # Title
    ws['A1'] = "GAP ANALYSIS & LIQUIDITY RATIOS"
    ws['A1'].font = Font(bold=True, size=16, color='1a1a2e')
    ws.merge_cells('A1:F1')
    
    # Gap Analysis
    ws['A3'] = "INTEREST RATE GAP ANALYSIS"
    ws['A3'].font = Font(bold=True, size=12)
    
    headers = ['Maturity Bucket', 'RSA ($M)', 'RSL ($M)', 'Gap ($M)', 'Cumulative Gap']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=4, column=col, value=header)
        apply_header_style(cell)
    
    buckets = [
        ('0-30 days', 50, 60),
        ('31-90 days', 80, 70),
        ('91-180 days', 60, 50),
        ('181-365 days', 40, 120),
        ('1-3 years', 150, 100),
        ('3-5 years', 100, 80),
        ('Over 5 years', 70, 50),
    ]
    
    for row, (bucket, rsa, rsl) in enumerate(buckets, 5):
        ws.cell(row=row, column=1, value=bucket)
        ws.cell(row=row, column=2, value=rsa)
        ws.cell(row=row, column=3, value=rsl)
        ws.cell(row=row, column=4, value=f"=B{row}-C{row}")
        if row == 5:
            ws.cell(row=row, column=5, value=f"=D{row}")
        else:
            ws.cell(row=row, column=5, value=f"=E{row-1}+D{row}")
    
    # LCR Section
    ws['A14'] = "LIQUIDITY COVERAGE RATIO (LCR)"
    ws['A14'].font = Font(bold=True, size=12)
    
    ws['A15'] = "HQLA Level 1 ($M)"
    ws['B15'] = 50
    ws['A16'] = "HQLA Level 2A ($M)"
    ws['B16'] = 30
    ws['A17'] = "HQLA Level 2B ($M)"
    ws['B17'] = 20
    ws['A18'] = "Total HQLA"
    ws['B18'] = "=B15+B16*0.85+B17*0.5"
    
    ws['A20'] = "Net Cash Outflows ($M)"
    ws['B20'] = 60
    
    ws['A22'] = "LCR (%)"
    ws['B22'] = "=B18/B20*100"
    ws['A23'] = "Minimum Required"
    ws['B23'] = "100%"
    ws['A24'] = "Compliant?"
    ws['B24'] = '=IF(B22>=100,"YES","NO")'
    
    # NSFR Section
    ws['D14'] = "NET STABLE FUNDING RATIO (NSFR)"
    ws['D14'].font = Font(bold=True, size=12)
    
    ws['D15'] = "Available Stable Funding ($M)"
    ws['E15'] = 250
    ws['D16'] = "Required Stable Funding ($M)"
    ws['E16'] = 220
    ws['D18'] = "NSFR (%)"
    ws['E18'] = "=E15/E16*100"
    ws['D19'] = "Compliant?"
    ws['E19'] = '=IF(E18>=100,"YES","NO")'
    
    ws.column_dimensions['A'].width = 25
    ws.column_dimensions['D'].width = 30
    
    wb.save('/home/ubuntu/repos/RiskLearning/labs/chapter5_gap_analysis.xlsx')
    print("Created: chapter5_gap_analysis.xlsx")


def create_operational_risk_template():
    """Create Chapter 6: Operational Risk Template."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Operational Risk"
    
    # Title
    ws['A1'] = "OPERATIONAL RISK TRACKER"
    ws['A1'].font = Font(bold=True, size=16, color='1a1a2e')
    ws.merge_cells('A1:G1')
    
    # Event Log
    ws['A3'] = "RISK EVENT LOG"
    ws['A3'].font = Font(bold=True, size=12)
    
    headers = ['Event ID', 'Date', 'Category', 'Description', 'Loss ($)', 'Recovery ($)', 'Net Loss ($)']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=4, column=col, value=header)
        apply_header_style(cell)
        ws.column_dimensions[get_column_letter(col)].width = 15
    
    events = [
        ('OR001', '2024-01-15', 'Internal Fraud', 'Unauthorized trading', 500000, 50000),
        ('OR002', '2024-02-20', 'External Fraud', 'Phishing attack', 250000, 100000),
        ('OR003', '2024-03-10', 'System Failure', 'Core banking outage', 800000, 0),
        ('OR004', '2024-04-05', 'Process Failure', 'Settlement error', 150000, 75000),
        ('OR005', '2024-05-15', 'Compliance', 'Regulatory fine', 1200000, 0),
    ]
    
    for row, event in enumerate(events, 5):
        for col, value in enumerate(event, 1):
            ws.cell(row=row, column=col, value=value)
        ws.cell(row=row, column=7, value=f"=E{row}-F{row}")
    
    # Summary
    ws['A11'] = "SUMMARY"
    ws['A11'].font = Font(bold=True)
    ws['A12'] = "Total Events"
    ws['B12'] = "=COUNTA(A5:A9)"
    ws['A13'] = "Total Loss"
    ws['B13'] = "=SUM(E5:E9)"
    ws['A14'] = "Total Recovery"
    ws['B14'] = "=SUM(F5:F9)"
    ws['A15'] = "Net Loss"
    ws['B15'] = "=SUM(G5:G9)"
    
    # BIA Capital Calculation
    ws['A18'] = "CAPITAL CALCULATION (BIA)"
    ws['A18'].font = Font(bold=True, size=12)
    
    ws['A19'] = "Gross Income Year 1 ($M)"
    ws['B19'] = 50
    ws['A20'] = "Gross Income Year 2 ($M)"
    ws['B20'] = 55
    ws['A21'] = "Gross Income Year 3 ($M)"
    ws['B21'] = 48
    ws['A22'] = "Average Gross Income"
    ws['B22'] = "=AVERAGE(B19:B21)"
    ws['A23'] = "Alpha Factor"
    ws['B23'] = "15%"
    ws['A24'] = "Required Capital ($M)"
    ws['B24'] = "=B22*0.15"
    
    # KRI Dashboard
    ws['D18'] = "KEY RISK INDICATORS"
    ws['D18'].font = Font(bold=True, size=12)
    
    kri_headers = ['KRI', 'Value', 'Threshold', 'Status']
    for col, header in enumerate(kri_headers, 4):
        cell = ws.cell(row=19, column=col, value=header)
        apply_header_style(cell)
    
    kris = [
        ('System Downtime (hrs)', 3.5, 8),
        ('Failed Transactions (%)', 1.5, 3),
        ('Staff Turnover (%)', 18, 25),
        ('Audit Findings', 7, 10),
    ]
    
    for row, (kri, value, threshold) in enumerate(kris, 20):
        ws.cell(row=row, column=4, value=kri)
        ws.cell(row=row, column=5, value=value)
        ws.cell(row=row, column=6, value=threshold)
        ws.cell(row=row, column=7, value=f'=IF(E{row}<F{row},"GREEN","RED")')
    
    ws.column_dimensions['D'].width = 25
    
    wb.save('/home/ubuntu/repos/RiskLearning/labs/chapter6_operational_risk.xlsx')
    print("Created: chapter6_operational_risk.xlsx")


def create_insurance_premium_template():
    """Create Chapter 7: Insurance Premium Template."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Premium Calculator"
    
    # Title
    ws['A1'] = "INSURANCE PREMIUM CALCULATOR"
    ws['A1'].font = Font(bold=True, size=16, color='1a1a2e')
    ws.merge_cells('A1:D1')
    
    # Pure Premium Method
    ws['A3'] = "PURE PREMIUM METHOD"
    ws['A3'].font = Font(bold=True, size=12)
    
    ws['A4'] = "Expected Claims ($)"
    ws['B4'] = 5000000
    ws['A5'] = "Number of Policies"
    ws['B5'] = 10000
    ws['A6'] = "Pure Premium"
    ws['B6'] = "=B4/B5"
    ws['A7'] = "Expense Loading (20%)"
    ws['B7'] = "=B6*0.2"
    ws['A8'] = "Profit Loading (10%)"
    ws['B8'] = "=B6*0.1"
    ws['A9'] = "Contingency (5%)"
    ws['B9'] = "=B6*0.05"
    ws['A10'] = "Gross Premium"
    ws['B10'] = "=B6+B7+B8+B9"
    ws['A10'].font = Font(bold=True)
    
    # Motor Insurance
    ws['A13'] = "MOTOR INSURANCE PREMIUM"
    ws['A13'].font = Font(bold=True, size=12)
    
    ws['A14'] = "Vehicle Value ($)"
    ws['B14'] = 30000
    ws['A15'] = "Vehicle Age (years)"
    ws['B15'] = 2
    ws['A16'] = "Driver Age"
    ws['B16'] = 35
    ws['A17'] = "No Claim Years"
    ws['B17'] = 3
    ws['A18'] = "Coverage Type"
    ws['B18'] = "Comprehensive"
    
    ws['A20'] = "Base Rate"
    ws['B20'] = "3%"
    ws['A21'] = "Base Premium"
    ws['B21'] = "=B14*0.03"
    ws['A22'] = "NCB Discount"
    ws['B22'] = "35%"
    ws['A23'] = "NCB Amount"
    ws['B23'] = "=B21*0.35"
    ws['A24'] = "Final Premium"
    ws['B24'] = "=B21-B23"
    ws['A24'].font = Font(bold=True)
    
    # Claim Settlement
    ws['D3'] = "CLAIM SETTLEMENT"
    ws['D3'].font = Font(bold=True, size=12)
    
    ws['D4'] = "Loss Amount ($)"
    ws['E4'] = 50000
    ws['D5'] = "Sum Insured ($)"
    ws['E5'] = 100000
    ws['D6'] = "Market Value ($)"
    ws['E6'] = 45000
    ws['D7'] = "Deductible ($)"
    ws['E7'] = 1000
    
    ws['D9'] = "Max Payable"
    ws['E9'] = "=MIN(E4,E5,E6)"
    ws['D10'] = "Settlement Amount"
    ws['E10'] = "=MAX(0,E9-E7)"
    ws['D10'].font = Font(bold=True)
    
    # Average Clause
    ws['D13'] = "AVERAGE CLAUSE"
    ws['D13'].font = Font(bold=True, size=12)
    
    ws['D14'] = "Actual Value ($)"
    ws['E14'] = 100000
    ws['D15'] = "Sum Insured ($)"
    ws['E15'] = 60000
    ws['D16'] = "Loss Amount ($)"
    ws['E16'] = 40000
    ws['D17'] = "Insurance Ratio"
    ws['E17'] = "=E15/E14"
    ws['D18'] = "Settlement (with average)"
    ws['E18'] = "=E16*E17"
    
    ws.column_dimensions['A'].width = 22
    ws.column_dimensions['D'].width = 22
    
    wb.save('/home/ubuntu/repos/RiskLearning/labs/chapter7_insurance_premium.xlsx')
    print("Created: chapter7_insurance_premium.xlsx")


def create_solvency_template():
    """Create Chapter 8: Solvency Calculator Template."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Solvency Calculator"
    
    # Title
    ws['A1'] = "SOLVENCY MARGIN CALCULATOR"
    ws['A1'].font = Font(bold=True, size=16, color='1a1a2e')
    ws.merge_cells('A1:D1')
    
    # Life Insurance RSM
    ws['A3'] = "LIFE INSURANCE - RSM"
    ws['A3'].font = Font(bold=True, size=12)
    
    ws['A4'] = "Mathematical Reserves ($M)"
    ws['B4'] = 500
    ws['A5'] = "Sum at Risk ($M)"
    ws['B5'] = 2000
    ws['A6'] = "RSM (4% reserves + 0.3% SAR)"
    ws['B6'] = "=B4*0.04+B5*0.003"
    ws['A7'] = "RSM Minimum (1% reserves)"
    ws['B7'] = "=B4*0.01"
    ws['A8'] = "Required Solvency Margin"
    ws['B8'] = "=MAX(B6,B7)"
    ws['A8'].font = Font(bold=True)
    
    # General Insurance RSM
    ws['A11'] = "GENERAL INSURANCE - RSM"
    ws['A11'].font = Font(bold=True, size=12)
    
    ws['A12'] = "Net Premium ($M)"
    ws['B12'] = 200
    ws['A13'] = "Net Claims ($M)"
    ws['B13'] = 120
    ws['A14'] = "RSM (20% premium)"
    ws['B14'] = "=B12*0.2"
    ws['A15'] = "RSM (30% claims)"
    ws['B15'] = "=B13*0.3"
    ws['A16'] = "Required Solvency Margin"
    ws['B16'] = "=MAX(B14,B15)"
    ws['A16'].font = Font(bold=True)
    
    # Solvency Ratio
    ws['A19'] = "SOLVENCY RATIO ANALYSIS"
    ws['A19'].font = Font(bold=True, size=12)
    
    ws['A20'] = "Total Assets ($M)"
    ws['B20'] = 600
    ws['A21'] = "Total Liabilities ($M)"
    ws['B21'] = 520
    ws['A22'] = "Available Solvency Margin"
    ws['B22'] = "=B20-B21"
    ws['A23'] = "Required Solvency Margin"
    ws['B23'] = 40
    ws['A24'] = "Solvency Ratio (%)"
    ws['B24'] = "=B22/B23*100"
    ws['A25'] = "Minimum Required"
    ws['B25'] = "150%"
    ws['A26'] = "Compliant?"
    ws['B26'] = '=IF(B24>=150,"YES","NO")'
    ws['A26'].font = Font(bold=True)
    
    # Combined Ratio
    ws['D3'] = "COMBINED RATIO ANALYSIS"
    ws['D3'].font = Font(bold=True, size=12)
    
    ws['D4'] = "Net Premium ($M)"
    ws['E4'] = 100
    ws['D5'] = "Claims Incurred ($M)"
    ws['E5'] = 65
    ws['D6'] = "Operating Expenses ($M)"
    ws['E6'] = 30
    
    ws['D8'] = "Loss Ratio"
    ws['E8'] = "=E5/E4*100"
    ws['D9'] = "Expense Ratio"
    ws['E9'] = "=E6/E4*100"
    ws['D10'] = "Combined Ratio"
    ws['E10'] = "=E8+E9"
    ws['D10'].font = Font(bold=True)
    
    ws['D12'] = "Underwriting Result"
    ws['E12'] = "=E4-E5-E6"
    ws['D13'] = "Profitable?"
    ws['E13'] = '=IF(E10<100,"YES","NO")'
    
    ws.column_dimensions['A'].width = 28
    ws.column_dimensions['D'].width = 25
    
    wb.save('/home/ubuntu/repos/RiskLearning/labs/chapter8_solvency_calculator.xlsx')
    print("Created: chapter8_solvency_calculator.xlsx")


if __name__ == "__main__":
    print("Creating Excel templates for Financial Risk Masterclass...")
    print("=" * 50)
    
    create_risk_assessment_template()
    create_var_calculator_template()
    create_strategy_comparison_template()
    create_credit_scoring_template()
    create_gap_analysis_template()
    create_operational_risk_template()
    create_insurance_premium_template()
    create_solvency_template()
    
    print("=" * 50)
    print("All Excel templates created successfully!")
