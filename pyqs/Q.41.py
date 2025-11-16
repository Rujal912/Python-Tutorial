def Grade(n, a):
    elements = []
    for i in a:
        if 10<=i<=40:
            elements.append('F')
        elif 41<=i<=50:
            elements.append('C')
        elif 51<=i<=60:
            elements.append('B')
        elif 61<=i<=80:
            elements.append('A')
        elif 81<=i<=100:
            elements.append('S')
        else:
            elements.append('invalid')
    return elements

print(Grade(5,[81,61,51,41,11,-1]))