name = str(input("Hello, whats your name? "))
print("Hello",name,"im going to calculate your grade!")

grade_choice = int(input("What was your score from 1-100? "))
if 100>= grade_choice >90:
    print("Grade A! Well Done!")
elif 90>= grade_choice >80:
    print("Grade B! Well Done!")
elif 80>= grade_choice >70:
    print("Grade C! Room For Improvement!")
elif 70>= grade_choice >60:
    print("Grade D! Aim Higher!")
elif 60>= grade_choice >50:
    print("Grade E! More Effort Required!")
elif 50>= grade_choice >=0:
    print("FAIL! Retake Required!")
else:
    print("Please Enter a score between 0-100!")

print("Thank You for using this Calculator!")