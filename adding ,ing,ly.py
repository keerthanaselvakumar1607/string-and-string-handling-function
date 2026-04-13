a=input("enter the string")
l=len(a)
if a[-3]=='i' and a[-2]=='n' and a[-1]=='g':
    print(a+"ly")
elif l>=3:
    print(a+"ing")
else:
    print(a)
