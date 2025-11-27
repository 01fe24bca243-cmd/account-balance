import sys

if len(sys.argv) == 3:
    balance = float(sys.argv[1])
    deposit = float(sys.argv[2])
else:
    print("No input provided. Using default values...")
    balance = 1000   # default balance
    deposit = 500    # default deposit

updated = balance + deposit

print("Updated Balance:", updated)
