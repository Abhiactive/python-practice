def change_case(s):
    new_s= s.capitalize()
    return new_s

if __name__ == "__main__":
    s= input("Enter city name: ")

    result = change_case(s)
    print(result)