s=input("enter the string")
i=0
newstr=" "
while i<=len(s)-1:
    data=s[i]
    ascii=ord(data)
    if ascii>=65 and ascii<=90:
      newstr=ascii+32
      conchar=chr(ascii)
      newstr=newstr+conchar
    else:
      newstr=newstr+data
    i=i+1
     print(newstr)




