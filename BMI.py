#BMI CALCULATOR
height=float(input('Enter the height in meter :'))
weight=int(input('Enter the weight in kg'))
n=input('Enter your name :')
a=int(input('Enter your Aadhar number :'))
bmi=weight/((height)*(height))
print("*****************************************************")
print("Body Mass index report")
print("*****************************************************")
print("Name=",n)
print("Aadhar no :",a)
print("Weight =",weight)
print("Height =",height)
print("BMI =",bmi)
print("Your BMI is calculated")
if bmi<16 :
    print('You are Extremely underweight')
    print('Add extra calories to your meals and do some exercises to increase your appetite')
elif bmi>=16 and bmi<=18.5 :
    print('You are underweight')
    print(' Eat More high protein ')
elif bmi>=18.5 and bmi<25 :
    print("You are in a Normal weight")
    print("You are healthy")
elif bmi>=25 and bmi<(31-1) :
    print("You are overweight")
    print("Eat a balanced and do some diet")
else :
    print("You are Extremely overweight or obesity")
    print("Maintain very strict diet")
