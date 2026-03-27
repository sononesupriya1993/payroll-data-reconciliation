#  Payroll Data Reconciliation & Variance Tool

### The Problem I Solved
In my role as a Data Analyst, I managed payroll records for over 100,000 employees. Every month, we received "Client Data" that had to be perfectly reconciled against our "Master Database." Doing this manually was slow and prone to human error.

### The Solution
I built this Python-based reconciliation logic to automate the "Month-over-Month" audit. Instead of searching row-by-row, this tool automatically flags:
1.  **New Hires:** Employees present in the new data but missing from the master.
2.  **Terminations:** Employees in the master data who have dropped off the client list.
3.  **Salary Variances:** Identifying where a salary changed and categorizing them into **Bonuses/Raises** (Positive) and **Potential Underpayments/Deductions** (Negative).

### Impact
* **Accuracy:** Maintained 99.5% - 100% payroll reporting accuracy.
* **Efficiency:** Reduced manual data validation time by approximately 40%.

### How to Run
1. Ensure you have `pandas` installed: `pip install pandas`
2. Run the `reconcile.py` script.
3. The tool will generate a **Reconciliation Report** in your terminal identifying Headcount changes and Salary variances.

###  Future Scalability & Advanced Parameters
While this version covers the fundamentals of Headcount and Salary variance, real-world payroll involves complex variables. In a production environment, I would expand this tool to include:

* **Variable Pay Logic:** Distinguishing between base salary raises and one-time bonuses/commission.
* **Currency Conversion:** Handling multi-country payrolls where exchange rates affect the 'Master' vs 'Client' totals.
* **Tax/Deduction Validation:** Cross-referencing local tax laws against net pay.
* **Retroactive Pay:** Identifying payments made for previous cycles to avoid "False Positive" variances.
* **Fringe Benefits:** Reconciling non-monetary benefits (Housing, Car Allowances).

---
**Connect with me:**
[LinkedIn Profile](www.linkedin.com/in/supriya-sonone-355a89252) | [Portfolio Website](https://sononesupriya1993.github.io/supriyasonone93.github.io/)

*Created by Supriya Sonone | Data Scientist & Finance MBA*