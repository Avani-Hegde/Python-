# count the variables
# a=input("eneter the string")
# count=0
# for char in a:
#     print(char)
#     count=count+1
# print(count)
# ***********************************************************************

# write a program to count the number of vowels presnet in a string
# a=input("enter a string")
# count=0
# i=0
# while i<len(a):
#     if a[i] in "aeiouAEIOU":
#         count=count+1
#     i=i+1
# print(count)
# *************************************************************
#  wap to reverse a string  without using slice  operator
# a=input("enter the string")
# i=len(a)-1
# rev=" "
# while i>0:
#     rev=rev+a[i]
#     i=i-1
# print(rev)

# write a program whetther a string is pallidrome or not
num = input("Enter a number: ")

if num == num[::-1]:
    print("Number is Palindrome")
else:
    print("Number is Not Palindrome")
