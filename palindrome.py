def check_palindrome(s):
    new_s = s[::-1]

    if s == new_s:
        return "String is Palindrome"
    else:
        return "String is not Palindrome"
    
if __name__ == "__main__":
    s = input("Enter the text: ")

    result =  check_palindrome(s)
    print(result)