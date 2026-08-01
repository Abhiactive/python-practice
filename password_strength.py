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
    
    score = 0

    
    if len(s) >= 8:
        score += 1
    if count_upper >= 1:
        score += 1
    if count_lower >= 1:
        score += 1
    if count_digit >= 1:
        score+=1
    if count_special >= 1:
        score += 1
    
    if score == 5:
        print("Strong Password")
    elif score <= 4 and score >=3:
        print("Moderate Password")
    else:
        print("Weak Password")


if __name__ == "__main__":
    s = input("Enter Password: ")

    password(s)