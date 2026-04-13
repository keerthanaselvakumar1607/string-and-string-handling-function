password=input("enter your password")
digit=False
lower=False
upper=False
special=False
if len(password)>8 or len(password)<15:
    print("the password is invalid")
else:
    for ch in password:
        if ch.isdigit():
            digit=True
        elif ch.islower():
            lower=True
        elif ch.isupper():
            upper=True
        else:
            special=True
    if digit==True and lower==True and upper==True and special==True:
        print("the password is valid")
    else:
        print("the password is not valid")