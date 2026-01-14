name = input("Enter your name: ")
age = int(input("Enter your age: "))


def new_person(name: str, age: int) -> tuple:
    if not name:
        raise ValueError("name is an empty string")
    if len(name.split()) < 2:
        raise ValueError("name contains less than 2 words")
    if len(name) > 40:
        raise ValueError("name is longer than 40 characters")
    if age < 0:
        raise ValueError("age cannot be negative")
    if age > 150:
        raise ValueError("too old")

    return (name, age)
