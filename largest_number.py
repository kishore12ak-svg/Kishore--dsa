numbers = [10, 25, 5, 40, 15]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("Largest number:", largest)

# Python's built-in alternative:
print("Largest number using max():", max(numbers))
