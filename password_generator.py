import random
import string

def generate_password(min_length, numbers = True, special_charcters = True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    char_pool = letters
    if numbers == True:
        char_pool += digits
    if special_charcters == True:
        char_pool += special
    while True:
        password = ''.join(random.choice(char_pool) for _ in range(min_length))
        has_number = any(c.isdigit() for c in password )
        has_special = any(c in special for c in password)
        if has_number==True and has_special==True:
            break
    return password

length_of_pass = int(input("enter the minimum length of the password: "))
need_numbers = input("do you want to include nnumbers: ")
need_special = input("do you want to include special characters: ")

if need_numbers == "y":
    need_numbers = True
else:
    need_numbers = False

if need_special == "y":
    need_special = True
else:
    need_special = False

password = generate_password(length_of_pass, need_numbers, need_special)
print(password)