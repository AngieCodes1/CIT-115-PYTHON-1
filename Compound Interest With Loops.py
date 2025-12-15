


# COMPOUND INTEREST WITH LOOPS

print(f"{'~~~~~~':<10}\t{'COMPOUND INTEREST':^20}\t{'~~~~~~':>10}")

#Set the original deposit and enter the loop
fDeposit = 0

# Input / Validation Statement For Deposit
while fDeposit < 1:
    try:
        fDeposit = float(input("What is the Original Deposit? (positive value): "))
        if fDeposit < 1:
            print("Input must be a positive number,greater than 0.")
    except ValueError:
        print("Input must be a numeric value.")



#Set the Interest Rate Percentage and enter the loop
fInterest_Rate = 0

#Input/Validation Statement for Interest Rate
while fInterest_Rate < 1:
    try:
        fInterest_Rate = float(input("What is the Interest Rate? (positive value): "))
        if fInterest_Rate < 1:
            print("Input must be a positive number, greater than 0.")
    except ValueError:
        print("Input must be a numeric value.")

        

# Get the Number of Months

iNumber_of_Months = 0

#Input/ Validation Statement

while iNumber_of_Months < 1:
    try:
        iNumber_of_Months = int(input("What is the Number of Months (positive value): "))
        if iNumber_of_Months < 1:
            print("Input must be a positive number, greater than 0.")
    except ValueError:
            print("Input must be a numeric value.")

#Set the goal amount

fGoal = -1

#Input/ Validation Statement for Goal

while fGoal < 0:
    try:
        fGoal = float(input("What is the Goal Amount? (can enter 0 but not negative): "))
        if fGoal < 0:
            print("Input must be a positive number or 0.")
    except ValueError:
        print("Input must be a numeric value.")
        
    
        



# Converting Interest Rate Percentage

fMonthly_Rate_Interest = (fInterest_Rate/100)/12


#Setting Account Balance for Loop

fAccount_Balance = fDeposit

# Loop Statement for compounding interest for # of months entered by user
for imonth in range(iNumber_of_Months):
    
    fInterest_for_month = fAccount_Balance * fMonthly_Rate_Interest
    
    fAccount_Balance += fInterest_for_month
    
    print(f"Month: {imonth + 1}   Account Balance is ${fAccount_Balance:,.2f}")


#Set variables for months and account balance to predict the # of months needed to reach goal

iMonths = 0

fAccount_Balance = fDeposit

while fAccount_Balance < fGoal:
    
    fInterest_for_month = fAccount_Balance * fMonthly_Rate_Interest
    
    fAccount_Balance += fInterest_for_month
    
    iMonths  += 1



#Display the Month Predictions

if iMonths == 1:
    print(f"It will take: {iMonths:,} month to reach the Goal of ${fGoal:,.2f}")

else:
    print(f"It will take: {iMonths:,} months to reach the Goal of ${fGoal:,.2f}")






    
