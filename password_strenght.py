def check_password_strength(password):
    if len(password) < 6:
        return "Weak password should contain alpha numeric character"

    elif len(password) <= 10:
        return "Medium"

    else:
        has_letter = False
        has_digit = False

        for char in password:
            if char.isalpha():
                has_letter = True
            if char.isdigit():
                has_digit = True

        if has_letter and has_digit:
            return "Strong"
        else:
            return "Medium"


user_password = input("Enter your password: ")
print(check_password_strength(user_password))

