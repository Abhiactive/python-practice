def median(list1):
    list2 = []


    for i in range(len(list1)):
        for j in range(len(list1)-1):
            if list1[j] > list1[j+1]:
                list1[j], list1[j+1] = list1[j+1], list1[j]

    if len(list1)%2 == 0:
        median_term1 = int(len(list1)/2)-1
        median = (list1[median_term1] + list1[median_term1+1])/2
    else:
        median_term = int((len(list1)+1)/2)-1
        median = list1[median_term]
    return median

if __name__ == "__main__":
    list1 = [2,3,1,6,5,4]

    result = median(list1)
    print(result)