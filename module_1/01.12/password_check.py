upper_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lower_alphabet = "abcdefghijklmnopqrstuvwxyz"
digits_alphabet = "0123456789"
special_alphabet = "!@#$%^&*(),.?\':{}|<>"

def password_check(password:str):
    result=[]
    if len(password)<8:
        result.append("password must be longer than that.")

    digit_count = 0
    upper_count = 0
    lower_count = 0
    special_count = 0

    for char in password:
        if char in digits_alphabet:
            digit_count += 1
        if char in upper_alphabet:
            upper_count += 1
        if char in lower_alphabet:
            lower_count += 1
        if char in special_alphabet:
            special_count += 1

    if digit_count == 0:
        result.append("password must contain at least one digit.")
    if upper_count == 0:
        result.append("password must contain at least one uppercase letter.")
    if lower_count == 0:
        result.append("password must contain at least one lowercase letter.")
    if special_count == 0:
        result.append("password must contain at least one special symbol.")

    if not result:
        return "Password is strong and valid!"

    return result
password=input("пароль: ")

print(password_check(password))