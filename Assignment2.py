grade = int(input("enter your score:"))
if grade <=100 and grade>=90:
    print("Grade A")
elif grade <=89 and grade>=80:
    print ("Grade B")
elif grade>=70 and grade<=79:
    print("Grade C")
elif grade<70:
    print("Failed")