import random
import string
def generate_password(min_length,numbers=True,special_char=True):
    letters=string.ascii_letters
    digits=string.digits
    special=string.punctuation
    characters=letters
    if numbers:
        characters+=digits
    if special_char:
        characters+= special
    
    pwd=""
    meet_criteria=False
    has_a_number=False
    has_a_special=False
    while not meet_criteria or len(pwd)<min_length:
        new_char=random.choice(characters)
        pwd+=new_char
        if new_char  in digits:
            has_a_number=True
        if new_char in special:
            has_a_special=True
        meet_criteria=True
        if numbers:
            meet_criteria=has_a_number
        if special_char:
            meet_criteria=meet_criteria and has_a_special

    return pwd

print("Welcome to password generator")
min_length=int(input("enter minimum length of the password"))
want_num=input("Do you want to have numbers Y/N").lower()=="y"
want_special=input("Do you want to have special characters y/n").lower()=="y"
password=generate_password(min_length,want_num,want_special)

print(f"YOUR PASSWORD\n")
print(password)