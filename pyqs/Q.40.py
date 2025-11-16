def count_of_element(s):
    Alphabets = 0
    Digits = 0
    Space = 0
    Special_Character = 0

    for i in s:
        if i.isalpha():
            Alphabets += 1
        elif i.isdigit():
            Digits += 1
        elif i.isspace():
            Space += 1
        else:
            Special_Character += 1
    return Alphabets,Digits,Space,Special_Character

print(count_of_element("Amcatuff@ #% 123"))