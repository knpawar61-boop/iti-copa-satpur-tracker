# Version 0.2 - ITI Satupur COPA Marks & Gold Standard Checker 
name = input("Enter student name: ")
practical = int(input("Enter Trade Theory marks (out of 250): "))
theory = int(input("Enter Trade Theory marks (out of 100): "))

total = practical + theory
percent = (total / 350) * 100

print("Student:", name)
print("Total Marks", total)
print("Percentage:", round(percent, 2),  "%")


if percent >= 90:
    print("Status: GOLD MEDAL STANDARD (90%+)")
else:
    print("Status: Keep Pushing for 90%+")
    
