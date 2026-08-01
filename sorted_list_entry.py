def insert_value(list1, n):
    for i in range(len(list1)):
        if list1[i] < n:
            continue
        else:
            list1.insert(i,n)
        break
    return list1

if __name__ == "__main__":
    my_list = [10,30,40,65,90]
    input = 35

    print(insert_value(my_list, input))