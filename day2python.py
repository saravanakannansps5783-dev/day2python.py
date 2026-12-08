### Exercise 1: About me
Create variables for your **name**, **department**, **age** and **CGPA** (use any sample value). Print them in one sentence using an f-string.

*Expected output (example):* `I am Asha from AI and DS, age 18, CGPA 8.6`

name = "Saravana Kannan"
department = "AI and DS"
age = 18
cgpa = 8.6

print(f"I am {name}from {department} age {age} CGPA, {cgpa}")
output:
I am Saravana Kannanfrom AI and DS age 18 CGPA, 8.6

### Exercise 2: Find the type
Print the type of each value: `2026`, `98.5`, `"2026"`, `False`, `3 > 2`.

print(type(2026))
print(type(98.5))
print(type("2026"))
print(type(False))
print(type(3 > 2))# Write your code here
output:
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'bool'>

### Exercise 3: Total and average
Take marks of **3 subjects** as input from the user. Print the total and the average (2 decimal places).

Maths = 85
Science = 90
English = 88
print(f"Maths: {Maths}, Science: {Science}, English: {English}")
Total=Maths+Science+English
avg=Total/3
print(f"Total: {Total}, Average: {avg}")
output:
Maths: 85, Science: 90, English: 88
Total: 263, Average: 87.66666666666667

### Exercise 4: Celsius to Fahrenheit
Read a temperature in Celsius and convert it to Fahrenheit using `F = C x 9/5 + 32`.

*Test:* 37 C should give 98.6 F.

Temp = 37
print(f"Temperature: {Temp}°C")
F=(Temp*9/5)+32
print(f"Temperature in Fahrenheit: {F}°F")

output:
Temperature: 37°C
Temperature in Fahrenheit: 98.6°F

### Exercise 5: Area and perimeter
Read the length and breadth of a rectangular classroom (in metres). Print the area and perimeter.

length = 10
width = 5
area = length * width
perimeter= 2*(length+width)
print(f"Area of the rectangle: {area} and perimeter:{perimeter}")

output:
Area of the rectangle: 50 and perimeter:30