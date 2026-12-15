sub1=float(input("Enter subject 1 marks: "))
sub2=float(input("Enter subject 2 marks: "))
sub3=float(input("Enter subject 3 marks: "))
sub4=float(input("Enter subject 4 marks: "))
sub5=float(input("Enter subject 5 marks: "))

total = sub1+sub2+sub3+sub4+sub5
print("Total:", total)

per = total/500*100
print("Percentage:", per)

if per>=80:
    print("Grade A")
elif per>=70:
    print("Grade B")
elif per>=60:
    print("Grade C")
elif per>=40:
    print("Grade D")
else:
    print("Fail")