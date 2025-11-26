def calculate_emi(principal, annual_rate, years):
    monthly_rate = annual_rate / (12 * 100)
    months = years * 12

    emi = principal * monthly_rate * ((1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    total_payment = emi * months
    total_interest = total_payment - principal

    return emi, total_payment, total_interest


print("----- EMI Calculator -----")

principal = float(input("Enter Loan Amount (₹): "))
annual_rate = float(input("Enter Annual Interest Rate (%): "))
years = int(input("Enter Duration (years): "))

emi, total_payment, total_interest = calculate_emi(principal, annual_rate, years)

print("\n----- Results -----")
print(f"Monthly EMI: ₹{emi:.2f}")
print(f"Total Payment: ₹{total_payment:.2f}")
print(f"Total Interest: ₹{total_interest:.2f}")
