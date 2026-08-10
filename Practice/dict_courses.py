dict1 = {
  'Ankit': ('Python',),
  'Riya': ('Python', 'Tableau'),
  'Soham': ('SQL', 'Power BI'),
  'Neha': ('Python', 'SQL', 'Power BI')
}

list1 = []

name = []

for key in dict1:
    list1.append(dict1[key])
    if len(dict1[key]) == 2:
        name.append(key)

list2 = []

for i in list1:
    for j in i:
        if j in list2:
            continue
        else: 
            list2.append(j)




print(set(list2))
print(name)
    