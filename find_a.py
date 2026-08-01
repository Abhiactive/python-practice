def find_a(s):

    for i in range(len(s)):
        if s[i].lower() =='a':
            return i
        break
    return -1

if __name__ == "__main__":
    s = input("Enter String: ")

    result = find_a(s)
    print(result) 