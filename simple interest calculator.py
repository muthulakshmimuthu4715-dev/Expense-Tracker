principal = float(input("Enter Principal Amount: "))
rate = float(input("Enter Rate of Interest: "))
time = float(input("Enter Time in years: "))

# Calculate Simple Interest
simple_interest = (principal * rate * time) / 100

# Calculate Total Amount
total_amount = principal + simple_interest

# Display formatted output
print("\n----- Simple Interest Calculator -----")
print(f"Principal Amount : Rs.{principal:.2f}")
print(f"Rate of Interest : {rate:.2f}%")
print(f"Time             : {time:.2f} years")
print("--------------------------------------")
print(f"Simple Interest  : Rs.{simple_interest:.2f}")
print(f"Total Amount     : Rs.{total_amount:.2f}")
