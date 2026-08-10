def bill_splitter(bill_amt, tip, person):
    tip_amount = bill_amt * tip/100
    total_bill = bill_amt + tip_amount
    share = total_bill / person

    return tip_amount, total_bill, share

if __name__ == "__main__":
    bill_amt = float(input("Enter bill amount: "))
    tip = float(input("Enter tip%: "))
    person = int(input("Enter total people: "))

    result1, result2, result3 = bill_splitter(bill_amt, tip, person)

    print("Tip: ", result1)
    print("Total Bill (with tip): ", result2)
    print("Each person should pay: ", result3)
