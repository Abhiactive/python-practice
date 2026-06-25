def count_a(s):
    cnt =0

    for i in s:
        if i.lower()=='a':
            cnt += 1
    return cnt

if __name__ == "__main__":
    s = input("Enter the text: ")

    result = count_a(s)
    print(result)