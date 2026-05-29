hight = float(input("enter your hight in cm: "))
weight = float(input("enter weight in kg: "))
BMI = weight / (hight / 100 )**2
print("your bmi is ", BMI)
if BMI <= 18.4:
    print("your are underweight.")
elif BMI <= 24.9:
    print("your healthy")
elif BMI <= 29.9:
    print("your over weight")
elif BMI <= 34.9:
    print("your severly over weight")
elif BMI <= 39.9:
    print("you obese")
else:
    print("your severely obese")