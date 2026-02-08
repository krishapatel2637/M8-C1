# Input from user
total_days = int(input("Enter total number of working days: "))
absent_days = int(input("Enter total number of days absent: "))

# Calculate present days
present_days = total_days - absent_days

# Calculate attendance percentage
percentage = (present_days / total_days) * 100

print("Attendance Percentage:", percentage)

# Check eligibility
if percentage < 75:
    print("You are NOT allowed to sit in the exam.")
else:
    print("You are allowed to sit in the exam.")
