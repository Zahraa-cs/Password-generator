import random
import string
password=[]
print("Welcome to the Password Generator!")
length=int(input("Enter the total number of characters in the password:"))
letters=int(input("Enter the number of letters in the password:"))
numbers=int(input("Enter the number of numbers in the password:"))
symbols=int(input("Enter the number of symbols in the password:"))
if letters+numbers+symbols!=length:
    print("Invalid input, the sum of letters ,numbers and symbols does not match the password length")
else:
    let=random.choices(string.ascii_letters,k=letters) 
    password.extend(let)
    num=random.choices(string.digits,k=numbers)
    password.extend(num)
    sym=random.choices(string.punctuation,k=symbols)
    password.extend(sym)
    random.shuffle(password)
    final_password="".join(password)
    print("Generated Password",final_password)