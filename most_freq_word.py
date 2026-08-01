a ="welcome to python"

dist1 ={}

for i in a:
    if i in dist1:
        dist1[i] = dist1[i] + 1
    else:
        dist1[i] = 1

highest = max(dist1.values())

for key in dist1:
    if dist1[key] == highest:
        print(key)