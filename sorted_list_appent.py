def insert_value(my_list, val):

    new_list = []
    inserted = False
    for i in range(len(my_list)):
        if not inserted and val < my_list[i]:
            new_list.append(val)
            inserted = True
        new_list.append(my_list[i])
    if not inserted:
        new_list.append(val)
    return new_list

if __name__ == "__main__":
    my_list = [10,30,40,65,90]
    input = 35

    print(insert_value(my_list, input))