def password(s):
    count_upper = 0
    count_lower = 0
    count_digit = 0
    count_special = 0

    for i in s:
        if i.islower():
            count_lower += 1
        elif i.isupper():
            count_upper += 1
        elif i.isdigit():
            count_digit += 1
        else:
            count_special += 1
    return count_lower, count_upper, count_digit, count_special

if __name__ == "__main__":
    s = input("Enter Password: ")

    lower, upper, digit, special = password(s)

    print("lower character: ", lower)
    print("upper character: ", upper)
    print("digit: ", digit)
    print("special: ", special)