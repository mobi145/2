
try:
    filename=input('file:')
    with open(filename, "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError as fe:
    print(f"File '{filename}' not found")