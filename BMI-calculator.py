height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))

BMI= weight / (height/100)**2
print("Your BMI is:", BMI)

if BMI < 18.5:
    print("You are underweight.")
elif BMI <= 24.9:
    print("You have a normal weight.")
elif BMI <= 29.9:
    print("You are overweight.")
elif BMI >= 30:
    print("You are obese.")
else:
    print("You are severely obese.")