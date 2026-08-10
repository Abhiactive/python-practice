def vowel_count(s):
    c=0
    for i in s:
        if i.lower() in ('a', 'e', 'i', 'o', 'u'):
            c +=1
    return c

if __name__ == "__main__":
    s= input("Enter the string: ")

    result = vowel_count(s)

    print(result)