### Exercise 1: Odd or even
Read a number and print whether it is **odd** or **even**.

n=int(input("enter a number:"))

if n%2 ==0:
    print(f"{n} is even")
else:
    print(f"{n} is odd")

10 is even

### Exercise 2: Largest of three
Read three numbers and print the largest using `if`, `elif` and `else` (do not use `max()`).

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print(a, "is largest")
elif b >= a and b >= c:
    print(b, "is largest")
else:
    print(c, "is largest")# Write your code here

20 is largest

### Exercise 3: Electricity bill
Read the units consumed and calculate the bill:
- first 100 units: free
- 101 to 200 units: Rs. 2.25 per unit
- above 200 units: Rs. 4.50 per unit

*Test:* 250 units -> 100 x 2.25 + 50 x 4.50 = Rs. 450.00 *(sample slab rates for practice)*

units = int(input("Enter units: "))

if units <= 100:
    bill = 0
elif units <= 200:
    bill = (units - 100) * 2.25
else:
    bill = (100 * 2.25) + (units - 200) * 4.50

print("Electricity bill: Rs.", format(bill, ".2f"))# Write your code here

Electricity bill: Rs. 450.00



### Exercise 4: Leap year
A year is a leap year if it is divisible by 4 **and not** by 100, **or** it is divisible by 400. Read a year and print whether it is a leap year.

*Test:* 2024 -> leap, 1900 -> not leap, 2000 -> leap.

year = int(input("Enter year: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year")
    # Write your code here

Leap year


### Exercise 5: Sum of 1 to n
Read `n` and print the sum 1 + 2 + ... + n using a `for` loop.

*Test:* n = 10 gives 55.

n = int(input("Enter n: "))
total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum:", total)# Write your code here

Sum: 28