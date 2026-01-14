def inscription():
    name = input("Who should I sign this to?:")
    file_name = input("Where should I save this to?:")
    content = f"Hi {name}, we hope you enjoyed learning python with us!"

    try:
        with open(file_name, "w") as f:
            f.write(content)
        print(f"inscription saved to {file_name}")
        print(content)
    except IOError:
        print(f"Error: could not write to file {file_name}")


inscription()
