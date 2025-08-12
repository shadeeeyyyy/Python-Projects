#install cryptography module if not already installed

from cryptography.fernet import Fernet

def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    file=open("key.key", "rb")
    key = file.read()
    file.close()
    return key

def add():
    user_name = input("platform name: ")
    password = input("password: ")
    with open('passwords.txt', 'a') as f:
        f.write(f"{user_name} | {fer.encrypt(password.encode()).decode()} \n")

def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user_name, password = data.split("|")
            print(f"user: {user_name}, password: {fer.decrypt(password.encode()).decode()}")

master_password = "123"
pwd = input("Enter your master password: ")
key = load_key() + master_password.encode()
fer = Fernet(key)
if pwd == master_password :
    while True:
        response = input("Do you want to add new password or view the existing? type 'exit' to exit (add/view): ").lower()
        if response == "add":
            add()
        elif response == "view":
            view()
        elif response == "exit":
            print("Exiting...")
            break
        else :
            print("Invalid option, please try again.")
else : 
    print("Wrong password, exiting...")
    exit()