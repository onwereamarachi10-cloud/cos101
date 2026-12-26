#STUDENT RESULT SUMMARY
name = input("Enter your name: ")
course_work = float(input("Enter your course work score: {between 0 and 30}"))
examination_score = float(input("Enter your examination score: {between 0 and 70}"))
if not 0 <= course_work <= 30:
    print("Error: course work must be between 0 and 30")
elif not 0 <= examination_score <= 70:
    print("Error: examination score must be between 0 and 70")
else:
    total_score = course_work + examination_score
    status = "Pass" if total_score >= 50 else "Resit required"
    print(f"Student Name: {name}")
    print(f"Total score: {total_score}")
    print(f"Status: {status}") 
    


    
    
                    
