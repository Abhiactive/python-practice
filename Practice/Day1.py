def compound_interest(principle, intrest_rate, tenure):
    amount = principle*((1+(intrest_rate/100))**tenure)
    return amount

if  __name__ == "__main__":
    principle =  int(input("Enter Principle Amount: "))
    intrest_rate =  float(input("Enter Rate of Intrest: "))
    tenure =  int(input("Enter Tenure in Years: "))

    Total_Amount = compound_interest(principle, intrest_rate, tenure)
    print("Total Amount: ", Total_Amount)