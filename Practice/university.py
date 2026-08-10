def university_detail(n):
    list1 =[]
    total_student = 0
    mean = 0

    for i in range(len(n)):
        list1.append(n[i][0])
        total_student += n[i][1]
        mean += n[i][2]

    mean = mean/3

    return list1, total_student, mean

if __name__ == "__main__":
    university = [
        ['California Institute of Technology', 2175, 37704],
        ['Harvard', 19627, 39849],
        ['Massachusetts Institute of Technology', 10566, 40732],
        ['Princeton', 7802, 37000],
        ['Rice', 5879, 35551],
        ['Stanford', 19535, 40569],
        ['Yale', 11701, 40500]
    ]

    university_name , total_student, mean= university_detail(university)

    print(university_name , total_student, mean)




