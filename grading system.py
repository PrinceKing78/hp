def grade_system(score):
    if score >= 90:
        return"Grade: A"
    elif score >= 80:
        return "Grade: B"
    elif score >= 70:
        return "Grade: C"
    elif score >= 60:
        return "Grade: D"
    else:
        return "Grade: F"

# Example usage
student_score = int(input("Enter the student's score: "))
print(grade_system(student_score))
