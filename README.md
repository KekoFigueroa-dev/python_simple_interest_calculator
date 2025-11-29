# Python Loan Calculator 💸

Small command-line app that simulates paying off a loan month by month.

You enter:
- Loan amount (principal)
- Annual interest rate (as a percent, e.g. 7.25)
- Desired monthly payment

The app then:
- Applies **monthly interest** (rate / 12)
- Makes a payment each month
- Stops when:
  - The loan is paid off, or
  - The principal starts growing (payment too small → loan will never be paid)

At the end it shows:
- How many months it took
- Total amount paid
- Total interest paid

## Run
python loan_calculator.py