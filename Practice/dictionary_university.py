def dist_uni(n):

    dist= {}

    for i in range(len(n)):
        dist[n[i][0]] = {
            "entrolled_students" : n[i][1],
            "fees" : n[i][2]
        }

    return dist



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

    result = dist_uni(university)
    print(result)