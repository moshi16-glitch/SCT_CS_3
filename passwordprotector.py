password = input("Enter your password: ")

has_upper = False
has_lower = False 
has_number = False
has_special = False

for letter in password:
    if letter.isupper():
        has_upper = True
    elif letter.islower():
        has_lower = True
    elif letter.isdigit():
        has_number = True
    else:
        has_special = True

score = 0

if has_upper:
        score += 1 
if has_lower:
        score += 1
if has_number:
        score += 1
if has_special:
        score += 1  
if len(password) >= 8:
        score += 1
if score < 3:
        print("Password is weak")
elif score < 5:
        print("Password is medium") 
else:
        print("Password is strong!!!!!!")            
