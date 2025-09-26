# ameir_dawson_assignment_3.py

student_name = "Ameir Dawson"
current_gpa = 3.20
study_hours = 25
social_points = 50
stress_level = 30

print("Welcome to College Life Adventure!")
print(f"Student: {student_name}")
print(f"GPA: {current_gpa:.2f}")
print(f"Study hours: {study_hours}")
print(f"Social points: {social_points}")
print(f"Stress level: {stress_level}")
print("-" * 40)

# Course Planning
print("Choose your course load:")
print("A) Light (12 credits)")
print("B) Standard (15 credits)")
print("C) Heavy (18 credits)")

choice = input("Your choice: ").strip().upper()

if choice == "A":
    if current_gpa >= 3.8:
        study_hours -= 1
        stress_level -= 3
    elif current_gpa <= 2.1:
        study_hours -= 6
        stress_level -= 12
        current_gpa += 0.10
    elif current_gpa >= 3.5:
        study_hours -= 2
        stress_level -= 5
    else:
        study_hours -= 3
        stress_level -= 7

elif choice == "B":
    if current_gpa >= 3.8:
        study_hours += 1
        stress_level += 2
    elif current_gpa <= 2.1:
        study_hours += 6
        stress_level += 10
    elif current_gpa < 2.5:
        study_hours += 5
        stress_level += 8
    elif current_gpa >= 3.0 and current_gpa < 3.8:
        study_hours += 3
        stress_level += 5
    else:
        study_hours += 2
        stress_level += 3

elif choice == "C":
    if current_gpa >= 3.8:
        study_hours += 9
        stress_level += 15
    elif current_gpa <= 2.1:
        study_hours += 14
        stress_level += 30
        current_gpa -= 0.20
    elif current_gpa >= 3.5:
        study_hours += 8
        stress_level += 12
    elif current_gpa >= 2.0:
        study_hours += 10
        stress_level += 18
    else:
        study_hours += 12
        stress_level += 25
        current_gpa -= 0.20

else:
    study_hours += 3
    stress_level += 5

stress_level = max(0, min(100, stress_level))

print("\nAfter course planning:")
print(f"Study hours: {study_hours}")
print(f"Stress level: {stress_level}")
print(f"GPA: {current_gpa:.2f}")
print("-" * 40)

# Study Strategy
study_options = ["Programming", "Math", "English", "History"]
print("Study Strategy Options:", ", ".join(study_options))
user_choice = input("Which subject? ").strip().title()

if user_choice in study_options:
    if user_choice == "Programming":
        # different outcomes using logical operators
        if current_gpa < 3.0 and stress_level > 40 and study_hours < 20:
            study_hours += 8
            current_gpa += 0.30
            social_points -= 12
            stress_level += 12
        elif current_gpa >= 3.5 or study_hours > 30:
            study_hours += 5
            current_gpa += 0.20
            social_points -= 5
            stress_level += 8
        else:
            study_hours += 4
            current_gpa += 0.10
            social_points -= 7
            stress_level += 6

    elif user_choice == "Math":
        if current_gpa <= 2.1 or stress_level > 70:
            study_hours += 7
            current_gpa += 0.25
            stress_level += 10
        elif (current_gpa > 2.1 and current_gpa < 3.8) and (social_points < 40):
            study_hours += 5
            current_gpa += 0.12
            social_points -= 3
            stress_level += 6
        else:
            study_hours += 3
            current_gpa += 0.08
            stress_level += 4

    elif user_choice == "English":
        # use 'not' logical operator to invert a condition
        if not (current_gpa < 3.0):
            study_hours += 1
            social_points += 8
            current_gpa += 0.05
            stress_level -= 3
        else:
            study_hours += 2
            social_points += 4
            current_gpa += 0.07
            stress_level -= 1

    elif user_choice == "History":
        if social_points >= 60 and current_gpa >= 3.0:
            study_hours += 1
            social_points += 10
            current_gpa += 0.02
        elif social_points < 30 or stress_level > 60:
            study_hours += 3
            stress_level += 5
            current_gpa += 0.03
        else:
            study_hours += 2
            social_points += 3
            current_gpa += 0.01

elif user_choice not in study_options:
    # explicit 'not in' handling for invalid input
    study_hours -= 2
    stress_level += 5

current_gpa = max(0.0, min(4.0, current_gpa))

print("\nAfter study strategy:")
print(f"Study hours: {study_hours}")
print(f"Social points: {social_points}")
print(f"GPA: {current_gpa:.2f}")
print(f"Stress level: {stress_level}")
print("-" * 40)

# Final Assessment
ready_input = input("Finals week! Take exams? (yes/no): ").strip().lower()

if ready_input == "yes":
    exam_ready = True
else:
    exam_ready = False

# use 'is' and 'is not' identity operators for precise checking
if exam_ready is True:
    if stress_level < 50:
        if study_hours >= 20:
            current_gpa += 0.30
            social_points -= 5
            ending = "Honor Roll"
        else:
            current_gpa += 0.10
            stress_level += 5
            ending = "Solid Pass"
    else:
        if study_hours >= 25 and current_gpa >= 3.0:
            current_gpa += 0.10
            stress_level -= 10
            ending = "Barely Aced"
        elif study_hours >= 15:
            current_gpa += 0.05
            stress_level -= 5
            ending = "Struggling Pass"
        else:
            current_gpa -= 0.30
            stress_level += 15
            ending = "Academic Probation"

elif exam_ready is not True:
    # different outcomes depend on high/low GPA
    if current_gpa >= 3.8:
        current_gpa -= 0.02
        social_points += 3
        ending = "Incomplete — Good Standing (High GPA)"
    elif current_gpa <= 2.1:
        current_gpa -= 0.30
        stress_level += 10
        ending = "Incomplete — At Risk (Low GPA)"
    else:
        current_gpa -= 0.10
        stress_level += 5
        ending = "Incomplete — At Risk"

current_gpa = max(0.0, min(4.0, current_gpa))
stress_level = max(0, min(100, stress_level))

print("\n=== FINAL RESULTS ===")
print(f"Ending: {ending}")
print(f"GPA: {current_gpa:.2f}")
print(f"Study Hours: {study_hours}")
print(f"Social Points: {social_points}")
print(f"Stress Level: {stress_level}")
