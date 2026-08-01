def leap_year(x):
    if (x%4 == 0 and x%100!=0) or (x%4 == 0 and x%100==0 and x%400 == 0):
            return "Leap Year"
    else:
            return "Not a Leap Year"

if __name__ == "__main__":
    year = int(input("Enter year: "))
    result = leap_year(year)
    print(result)