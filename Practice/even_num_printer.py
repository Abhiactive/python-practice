def print_even_num(n):
    for i in range(1,n):
        if i%2 == 0:
            print(i)

if __name__ == "__main__":
    n= int(input("Enter number: "))

    print_even_num(n)