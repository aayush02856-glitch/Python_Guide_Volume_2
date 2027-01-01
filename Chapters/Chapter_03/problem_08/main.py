from bank_utils import interest

def main():
    principal_amount = int(input("Enter Principal Amount : "))
    interest_percentage = float(input("Enter interest percentage : "))
    time_in_year = float(input("Enter time period (in year) : "))
    print("Interest : ",interest(principal_amount, interest_percentage, time_in_year))

main()