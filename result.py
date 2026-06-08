# Result Calculator

name = input("Enter Student Name: ")

sub1 = float(input("Enter Marks for Subject 1: "))
sub2 = float(input("Enter Marks for Subject 2: "))
sub3 = float(input("Enter Marks for Subject 3: "))
sub4 = float(input("Enter Marks for Subject 4: "))
sub5 = float(input("Enter Marks for Subject 5: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
percentage = total / 5

if percentage >= 90:
    grade = "A+"
elif percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 40:
    grade = "C"
else:
    grade = "Fail"

print("\n----- RESULT -----")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
