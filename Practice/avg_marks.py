marks = {
    'Ankit': [80, 90, 85],
    'Riya': [70, 60, 75],
    'Soham': [88, 92, 90]
}
name= []

for key, value in marks.items():
    avg = sum(value)/len(value)
    if avg > 80:
        name.append(key)

print(name)
        