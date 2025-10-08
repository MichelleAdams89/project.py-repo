#Exercise 1: Basic Variables
#Create variables to store:
name="Michelle"
age=20
favorite_programming_language="Python"
completed_today_class =True
print(name, age,favorite_programming_language,completed_today_class )

#Exercise 2: Variable Operations
num1= 15
num2=4
#Calculate two variables 
sum_result=num1+num2
difference=num1-num2
product=num1*num2
quotient=num1/num2
print("sum:",sum_result)
print("difference:",difference)
print("product:",product)
print("quotient:",quotient)

#Exercise 3: String Manipulation
first_name ="Michelle"
last_name="Adams"
fullName= first_name +" " + last_name
print("Full Name:",fullName)
print("Uppercase Name:", fullName.upper())
print(f"My name is {fullName}.Nice to meet you all!")

#Exercise 4: User Input Write a program that asks the user for:
#- Their favorite food
#- How many times they eat it per week
#Then display a summary message with this information.
favorite_food=input("What is your favorite food?")
Time_per_week=input("How many times they eat it per week")
print(f"You love{favorite_food}and you eat it {Time_per_week}times a week")

#Exercise 5: Type Conversion
#Fix this code by adding proper type conversions:
age = "25"
height = 5.8
print("I am " + age + " years old and " +str( height) + " feet tall")

#Exercise 6: Simple Calculator
#Create a temperature converter that:
# Stores a Celsius temperature
#- Converts it to Fahrenheit using: F = (C × 9/5) + 32
#- Prints both temperatures clearly
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print(f"Temperature in Celsius: {celsius}°C")
print(f"Temperature in Fahrenheit: {fahrenheit}°F")



