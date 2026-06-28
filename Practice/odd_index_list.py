def odd_index_list(s):
    new_s =[]

    for i in range(len(s)):
        if i%2 != 0:
            new_s.append(s[i])
    
    return new_s


if __name__ == "__main__":
    s = [1,2,3,4,5,6,7,8]

    result = odd_index_list(s)
    print(result)