def create_email(first_name, last_name, company):
    email = first_name[:2]+last_name[-3:]+"@"+company+".com"

    return email.lower()

if __name__ == "__main__":
    first_name = input("Enter First Name: ")
    last_name = input("Enter Last Name: ")
    company = input("Enter Company name: ")

    result = create_email(first_name, last_name, company)
    print(result)