a = [5, 2, 8, 1, 9]

dist1={'min' : a[0], 'max' : a[0]}

for i in range(len(a)):
    if dist1['min'] > a[i]:
        dist1['min'] = a[i]
    
    if dist1['max'] < a[i]:
        dist1['max'] = a[i]

print(dist1)