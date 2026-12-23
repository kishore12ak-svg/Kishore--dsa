def second_largest(numbers):
    numbers = list(set(numbers))

    if len(numbers) < 2:
        return None

    numbers.remove(max(numbers))

    return max(numbers)


print(second_largest([12, 7, 25, 25, 9]))
print(second_largest([-8, -3, -6]))
print(second_largest([5, 5]))
