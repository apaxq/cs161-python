PI =  3.1416

number = int(input("Please enter a whole number: "))

squarePerimeter = str(number * 4)
squareArea = str(pow(number, 2))

print("\nA square with side length of " + str(number))
print("\thas a perimeter of " + squarePerimeter)
print("\thas an area of " + squareArea)

circleRadius = number / 2
circleCircumference = str(2 * PI * circleRadius)
circleArea = str(PI * pow(circleRadius, 2.0))

print("\nA circle with a diameter of " + str(number))
print("\thas a radius of " + str(circleRadius))
print("\thas a circumference of " + circleCircumference)
print("\thas an area of " + circleArea)