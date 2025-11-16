import math
#Basic functions
def addition():
  a=int(input("Enter the first number"))
  b=int(input("Enter the second number"))
  c=a+b
  return f"Sum: {c}"
def subtraction():
  a=int(input("Enter the first number"))
  b=int(input("Enter the second number"))
  c=a-b
  return f"Diff: {c}"
def multiplication():
  a=int(input("Enter the first number"))
  b=int(input("Enter the second number"))
  c=a*b
  return f"Product: {c}"
def division():
  a=int(input("Enter the first number"))
  b=int(input("Enter the second number"))
  if b==0:
    print("Numbers cannot be divided by zero")
    return division()
  else:
    c=a/b
    return f"Quotient: {c}"

#Advanced function
def squareroot():
  a=int(input("Enter a no:"))
  if a<0:
    print("Enter valid input")
    return squareroot()
  else:
    c=math.sqrt(a)
    return f"Square root: {c}"
def power():
  a=int(input("Enter a no:"))
  b=int(input("Enter the power:"))
  c=math.pow(a,b)
  return f"{a}^{b}: {c}"
def logarithm():
  a=int(input("Enter a no:"))
  if a<=0:
    print("Math Error")
    return logarithm()
  else:
    c=math.log10(a)
    return f"Log10 value: {c}"
def sine():
  a=float(input("Enter angle in degrees:"))
  r=math.radians(a)
  c=math.sin(r)
  return f"Sine value: {c}"
def cosine():
  a=float(input("Enter angle in degrees:"))
  r=math.radians(a)
  c=math.cos(r)
  return f"Cosine value: {c}"
def tangent():
 a=float(input("Enter angle in degrees:"))
 r=math.radians(a)
 c=math.tan(r)
 return f"Tangent value: {c}"
def  factorial():
  a=int(input("Enter a no:"))
  if a<0:
    print("Math Error")
    return factorial()
  else:
    c=math.factorial(a)
    return f"Factorial of {a}:{c}"
def percentage():
  a=int(input("Enter the original no:"))
  b=int(input("Enter the percentage:"))
  c=a*b/100
  return f"{b}%  of {a}: {c}"
i="Y"
while i.upper()=="Y":
  #exception handling if string or other datatypes are given as input for n
  try:
    n=int(input("Enter the operation no you want too perform\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Power\n6.Squareroot\n7.Logarithm (base 10)\n8.Sine\n9.Cosine\n10.Tan\n11.Factorial\n12.Percentage\n"))
    match n:
      case 1:
        print(addition())
      case 2:
        print(subtraction())
      case  3:
        print(multiplication())
      case 4:
        print(division())
      case 5:
        print(power())
      case 6:
        print(squareroot())
      case 7:
        print(logarithm())
      case 8:
        print(sine())
      case 9:
        print(cosine())
      case  10:
        print(tangent())
      case 11:
        print(factorial())
      case 12:
        print(percentage())
      case _:
        print("Invalid input-Enter from (1-12)")
  except ValueError:
    print("Enter an integer")
  i=input("Do you want to continue (Y/N): ")
