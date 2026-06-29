def combine_lists(list1,list2):

    for i in list2:
        list1.append(i)
    return list1

if __name__ = "__main__":
    list1 = [1,2,3]
    list2 = [4,5,6]
    print(combine_lists(list1,list2))