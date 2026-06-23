def age_category(age):
    if age<13:
        return "Child"
    elif 13 >= age <=19:
        return "Teenager"
    else:
        return "Adult"

if __name__ == "__main__":
    age = int(input("Enter age in years: "))
    age_cat = age_category(age)
    print(age_cat)