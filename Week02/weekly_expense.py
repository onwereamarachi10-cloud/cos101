#Student Weekly Expense Calculator
student_name = input("Enter your name: ")
daily_transport_cost = float(input("Enter your daily transport cost: "))
daily_feeding_cost = float(input("Enter your daily feeding cost: "))
number_of_days_on_campus = int(input("Enter the number of days on campus: "))
other_expenses = float(input("Enter your other expenses for the week: "))
weekly_budget = float(input("Enter your weekly budget: "))
                      
transport_total = daily_transport_cost * number_of_days_on_campus
feeding_total = daily_feeding_cost * number_of_days_on_campus
weekly_total = transport_total + feeding_total + other_expenses
print(f"Student Name: {student_name}")
print(f"Transport Total: {transport_total:.2f}")
print(f"Feeding Total: {feeding_total:.2f}")
print(f"Weekly Total: {weekly_total:.2f}")
if weekly_total < weekly_budget:
                      print("Within Budget")
elif weekly_total == weekly_budget:
    print("Exactly on Budget")
else:
    print("Over budget")
    
    
