m1=float(input("enter mark for tamil:"))
m2=float(input("enter mark for english:"))
m3=float(input("enter mark for maths:"))
m4=float(input("enter mark for java:"))
m5=float(input("enter mark for csharp:"))
total=m1+m2+m3+m4+m5
percentage=total/5
if percentage>=90:
    grade="A+"
elif percentage>=80:
    grade="A"
elif percentage>=70:
    grade="B"
elif percentage>=60:
    grade="C"
elif percentage>=50:
    grade="D"
else:
    grade=fail
print("\n-----Result------")
print("tamil:",m1)
print("english:",m2)
print("maths:",m3)
print("java:",m4)
print("csharp:",m5)
print("\n Total Marks:", total)
print("percentage:",percentage)
print("grade:",grade)

    
    
