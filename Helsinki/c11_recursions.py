def add_numbers_to_list(numbers: list):
    if len(numbers) % 5 == 0:
        return
    else:
        next_number = numbers[-1] + 1
        numbers.append(next_number)
        add_numbers_to_list(numbers)


def recursive_sum(number: int):
    if number <= 1:
        return number
    else:
        return number + recursive_sum(number - 1)
    
print(recursive_sum(5))
