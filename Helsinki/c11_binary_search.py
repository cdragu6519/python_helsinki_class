
def binary_search(sequence: list[int], item_value: int):
    """
    Docstring for binary_search
    
    :param sequence: list of integers sorted
    :param item_value: int to search for

    return none if not found, return index and value if found
    """
    first_index = 0
    last_index = len(sequence) - 1

    while first_index <= last_index:
        middle_index = first_index + (last_index - first_index) // 2
        middle_value = sequence[middle_index]

        if middle_value == item_value:
            return middle_index 
        
        elif item_value < middle_value:
            last_index = middle_index - 1

        else:
            first_index = middle_index + 1

    return None

