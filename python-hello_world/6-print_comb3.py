#!/usr/bin/python3
for i in range(1, 100):
    number = "{:02d}".format(i)
    if number[0] < number[1]:
        if number == '89':
            print(number)
        else:
            print(number, end=", ")
