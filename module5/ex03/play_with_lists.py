numbers = [2, 8, 9, 48, 8, 22, -12, 2]

new_list = []

for number in numbers:
    if number > 5:
        new_list.append(number + 2)

new_set = set(new_list)

print(numbers)
print(new_set)