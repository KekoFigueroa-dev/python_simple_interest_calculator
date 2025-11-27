#Interest calculator app
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def get_loan_info():
    """Get the basic information of a loan and store it in a dictionary"""
    loan = {}
    loan["Initial Principal"] = float(input("\nEnter the loan ammount: "))
    loan["Current Principal"] = loan["Initial Principal"]
    loan["Rate"] = float(input("Enter the annual interest rate (0-100%) ")) / 100
    loan["Monthly Payment"] = float(input("Enter the monthly payment amount: "))
    loan["Months paid"] = 0
    loan["Money paid"] = 0
    
    return loan


def show_loan_info(loan):
    """Display the current status of a loan"""
    print("\n--- Current Loan Information ---")
    for key, value in loan.items():
        print(f"{key}: {value}")



def collect_interest(loan):
    """Update loan's principal based on the interest per month"""
    loan ["Current Principal"] += (loan["Current Principal"] * loan["Rate"]) / 12
    loan["Current Principal"] = round(loan["Current Principal"], 2)



def make_monthly_payment(loan):
    """Make a monthly payment on the loan's principal"""
    loan["Months paid"] += 1
    #You are required to make a full monthly payment
    if loan["Current Principal"] - loan["Monthly Payment"] >= 0:
        loan["Current Principal"] -= loan["Monthly Payment"]
        loan["Money paid"] += loan["Monthly Payment"]
    #You are not required to make a full payment
    else:
        loan["Money paid"] += loan["Current Principal"]
        loan["Current Principal"] = 0

    loan["Current Principal"] = round(loan["Current Principal"], 2)


def summerize_loan(loan):
    """Display the results of the loan after it has been paid off"""
    print(f"\n Congratulations! You have paid off your loan in {loan['Months paid']} months!")
    print(f"Your initial loan was ${loan["Initial Principal"]} at a rate of {100*loan['Rate']}%.")
    print(f"Your monthly payment was ${loan["Monthly Payment"]}.")
    print(f"You spent ${round(loan["Money paid"], 2)} in total to pay off the loan.")

    interest = round(loan["Money paid"] - loan["Initial Principal"], 2)
    print(f"You paid ${interest} in interest.")


#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#Main code
print("Welcome to the Python Loan Calculator!")
my_loan = get_loan_info()
show_loan_info(my_loan)
while my_loan["Current Principal"] > 0:
    if my_loan["Current Principal"] > my_loan["Initial Principal"]:
        break

    collect_interest(my_loan)
    make_monthly_payment(my_loan)
    show_loan_info(my_loan)

if my_loan["Current Principal"] <= 0:
    summerize_loan(my_loan)
else:
    print("You will never be able to pay off this loan with these terms.")