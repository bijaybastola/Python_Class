#BMI calculator and Interpretation
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

if height <= 0 and weight <= 0 :
    print("Please enter the valid height and weight!!")
else:
    bmi = weight / (height**2)
    if bmi < 18.5 :
        print(f"Your bmi value is {bmi}, and you are Underweight!")   
    elif bmi >= 18.5 and bmi <= 24.9 :
        print(f"Your bmi value is {bmi}, and you are Normal weight!") 
    elif bmi >= 25 and bmi <= 29.9 :
        print(f"Your bmi value is {bmi}, and you are Overweight!") 
    else :
        (f"Your bmi value is {bmi}, and you are Obese!") 
