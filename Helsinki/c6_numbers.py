def user_input(how_many: int):
    print(f"Please type in {how_many} numbers: ")
    numbers = []

    for i in range(how_many):
        number = int(input(f"Number{i + 1}: "))
        numbers.append(number)

    return numbers


def print_results(numbers: list):
    print("The numbers are:")
    for number in numbers:
        print(number)


def analyze(numbers: list):
    mean = sum(numbers) / len(numbers)
    return f"there are all together {len(numbers)}, the mean is {mean}, max is {max(numbers)}, min is {min(numbers)}"


inputs = user_input(4)
print_results(inputs)
analysis = analyze(inputs)
print(analysis)
