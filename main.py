# 1) Ask the student if they had a medical cause
medical_cause = input("Do you have a medical cause? (Y/N): ").strip().upper()

# 2) If medical cause is 'Y'
if medical_cause == 'Y':
    print("You are allowed to attend the exam.")

# 3) Otherwise
elif medical_cause == 'N':
    # a) Ask for attendance percentage
    atten = float(input("Enter your attendance percentage: "))

    # b) Check attendance
    if atten >= 75:
        print("Allowed")
    else:
        print("Not allowed")

# Optional: handle invalid input
else:
    print("Invalid input. Please enter 'Y' or 'N'.")