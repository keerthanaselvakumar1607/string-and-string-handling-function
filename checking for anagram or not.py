str1=input("enter a first string")
str2=input("enter a second string")
str1_clean=str1.replace("","").lower()
str2_clean=str2.replace("","").lower()
if sorted(str1)==sorted(str2):
    print("the string is anagram")
else:
    print("the string is not anagram")

