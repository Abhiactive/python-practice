def dist_item(a):
    dist = {}

    for i in range(len(a)):
        dist[a[i][1]] = a[i][2]

    return dist


if __name__ == "__main__":
    a = [(101, 'Keyboard', 799), (102, 'Mouse', 499)]

    result = dist_item(a)
    print(result)