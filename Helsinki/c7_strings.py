import string


def separate_char(my_string: str) -> tuple:
    letters = ""
    punct = ""
    other = ""

    for char in my_string:
        if char in string.ascii_letters:
            letters += char
        elif char in string.punctuation:
            punct += char
        else:
            other += char
    return (letters, punct, other)


parts = separate_char("Olé!!! Hey, are ümläüts wörking?")
print(parts[0])
print(parts[1])
print(parts[2])
