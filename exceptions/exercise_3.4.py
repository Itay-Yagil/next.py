import string

class UsernameContainsIllegalCharacter(Exception):
    def __init__(self, character, index):
        self.character = character
        self.index = index
    
    def __str__(self):
        return f"The username contains the illegal character: {self.character} at index {self.index}"

class UsernameTooShort(Exception):
    def __str__(self):
        return "The username is too short"

class UsernameTooLong(Exception):
    def __str__(self):
        return "The username is too long"

class PasswordMissingCharacter(Exception):
    def __str__(self):
        return "The password is missing a character"

class PasswordMissingCharacterUppercase(PasswordMissingCharacter):
    def __str__(self):
        return super().__str__() + "(Uppercase)"

class PasswordMissingCharacterLowercase(PasswordMissingCharacter):
    def __str__(self):
        return super().__str__() + "(Lowercase)"

class PasswordMissingCharacterDigit(PasswordMissingCharacter):
    def __str__(self):
        return super().__str__() + "(Digit)"

class PasswordMissingCharacterSpecial(PasswordMissingCharacter):
    def __str__(self):
        return super().__str__() + "(Special)"

class PasswordTooShort(Exception):
    def __str__(self):
        return "The password is too short"

class PasswordTooLong(Exception):
    def __str__(self):
        return "The password is too long"

def check_input(username: str, password: str):
    for i in range(len(username)):
        if not username[i].isalpha():
            raise UsernameContainsIllegalCharacter(username[i], i)

    if len(username) <= 3:
        raise UsernameTooShort

    if len(username) >= 16:
        raise UsernameTooLong
    
    contains_capitalized = False
    contains_non_capitalized = False
    contains_number = False
    contains_special_character = False
    for char in password:
        if char.isupper():
            contains_capitalized = True
        elif char.islower():
            contains_non_capitalized = True
        elif char.isdigit():
            contains_number = True
        elif char in string.punctuation:
            contains_special_character = True
    
    if not contains_capitalized:
        raise PasswordMissingCharacterUppercase
    
    if not contains_non_capitalized:
        raise PasswordMissingCharacterLowercase
    
    if not contains_number:
        raise PasswordMissingCharacterDigit
    
    if not contains_special_character:
        raise PasswordMissingCharacterSpecial
    
    if len(password) < 8:
        raise PasswordTooShort

    if len(username) > 40:
        raise PasswordTooLong

    print("OK")


def main():
    pass


if __name__ == "__main__":
    main()