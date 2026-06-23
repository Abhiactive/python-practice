def largest(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
    
if __name__ == "__main__":
    num1 = int(input("Enter 1st number: "))
    num2 = int(input("Enter 2st number: "))
    num3 = int(input("Enter 3st number: "))

    result = largest(num1, num2, num3)
    print(result)