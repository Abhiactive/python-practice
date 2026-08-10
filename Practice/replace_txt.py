def replace_txt(s):
    new_str = s.replace('a', 'b')

    return new_str


if __name__ == "__main__":

    s= input("Enter the string: ")

    result= replace_txt(s)

    print(result)