print("--- Tip Calculator ---")

bill = float(input("Bill amount: "))
tip_percentage = float(input("Tip percentage: "))
number_of_diners = int(input("Number of diners: "))

# calculate the tip amount from the percentage
tip = bill * (tip_percentage / 100)
total_bill = bill + tip
# how much an individual has to pay with a tip
bill_per_person = total_bill / number_of_diners

print(f"Tip: {tip:.2f}")
print(f"Total bill: {total_bill:.2f}")
print(f"Bill per head: {bill_per_person:.2f}")