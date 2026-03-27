import pandas as pd

def reconcile_payroll(master_df, client_df, join_col):
    """
    Compares Monthly Client Data against Master Data.
    """
    
    # 1. Merge datasets to find matches and mismatches
    comparison = pd.merge(
        master_df, 
        client_df, 
        on=join_col, 
        how='outer', 
        suffixes=('_Master', '_Client'),
        indicator=True
    )

    # 2. Identify Headcount Changes
    new_hires = comparison[comparison['_merge'] == 'right_only'].copy()
    terminations = comparison[comparison['_merge'] == 'left_only'].copy()

    # 3. Analyze Salary Variances for existing employees
    matched = comparison[comparison['_merge'] == 'both'].copy()
    
    # Calculate difference
    matched['Variance'] = matched['Monthly_Salary_Client'] - matched['Monthly_Salary_Master']
    
    # Categorize Variances
    # Bonuses/Raises (Positive Variance)
    bonuses = matched[matched['Variance'] > 0].copy()
    
    # Underpayments/Deductions (Negative Variance)
    underpayments = matched[matched['Variance'] < 0].copy()

    return new_hires, terminations, bonuses, underpayments

# --- EXECUTION PART ---
# Load CSVs
master_data = pd.read_csv(r"data/database_feb.csv")
client_data = pd.read_csv(r"data/client_march.csv")

# Run Function
hires, terms, bonus_list, underpay_list = reconcile_payroll(master_data, client_data, 'Employee_ID')

# Print Final Report
print("--- PAYROLL RECONCILIATION REPORT ---")
print(f"New Hires: {len(hires)}")
print(f"Terminations: {len(terms)}")
print(f"Bonuses/Raises Detected: {len(bonus_list)}")
print(f"Potential Underpayments: {len(underpay_list)}")
print("---------------------------------------")

if not bonus_list.empty:
    print("\nBonus Details:")
    print(bonus_list[['Employee_ID', 'Name_Client', 'Variance']])