a=input('enter the string:')
i=0
newstr=" "
while i<len(a):
    data=a[i]
    if data==" ":
        i=i+1
    else:
        newstr=newstr+data
        i=i+1
print(newstr)
