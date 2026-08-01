def odd_even(x):
    if x%2==0:
        return "even"
    else:
        return "odd"
    
if __name__ == "__main__":
    num= int(input("Enter the number: "))
    result = odd_even(num)
    print(result)