def word_length(s, n):
    list1= s.split()

    for i in list1:
        if len(i) >= n:
            print(i)

if __name__ == "__main__":
    s= input("Enter Text: ")
    n= int(input("Enter num: "))

    word_length(s,n)