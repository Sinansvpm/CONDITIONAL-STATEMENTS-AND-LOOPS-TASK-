#Q1
#Write a Python program that checks if a given year is a leap year.
#def is_leap_year(year):
 #   if (year % 4 == 0):
  #      if (year % 100 == 0):
   #         if (year % 400 == 0):
    #            return True
     #       else:
      #          return False
       # else:
        #    return True
   # else:
    #    return False
#year = int(input("Enter a year: "))
#if is_leap_year(year):
 #   print(f"{year} is a Leap Year")
#else:
 #   print(f"{year} is NOT a Leap Year")

#Q2
#: Write a program that converts a score (0-100) into a corresponding letter grade (A, B, C, D, F).
#def get_grade(score):
 #   if score >= 90:
  #      return "A"
   # elif score >= 80:
    #    return "B"
   # elif score >= 70:
    #    return "C"
   # elif score >= 60:
    #    return "D"
   # else:
    #    return "F"
#score = int(input("Enter the score (0-100): "))
#if 0 <= score <= 100:
 #   print(f"The grade for {score} is: {get_grade(score)}")
#else:
 #   print("Invalid score! Please enter a number between 0 and 100.")

#Q3
#Write a Python program that converts a temperature from Fahrenheit to Celsius or vice versa, based on user input.
#def fahrenheit_to_celsius(f):
 #   return (f - 32) * 5/9
#def celsius_to_fahrenheit(c):
 #   return (c * 9/5) + 32
#print("Temperature Conversion")
#print("1. Fahrenheit to Celsius")
#print("2. Celsius to Fahrenheit")
#choice = input("Enter your choice (1/2): ")
#if choice == "1":
 #   f = float(input("Enter temperature in Fahrenheit: "))
  #  c = fahrenheit_to_celsius(f)
   # print(f"{f}°F = {c:.2f}°C")
#elif choice == "2":
 #   c = float(input("Enter temperature in Celsius: "))
  #  f = celsius_to_fahrenheit(c)
   # print(f"{c}°C = {f:.2f}°F")
#else:
 #   print("Invalid choice! Please enter 1 or 2.")

#Q4
# Write a Python program that determines whether a triangle is equilateral, isosceles, or scalene based on its side lengths.
#def triangle_type(a, b, c):
 #   if a + b <= c or a + c <= b or b + c <= a:
  #      return "Not a valid triangle "
   # elif a == b == c:
    #    return "Equilateral triangle "
   # elif a == b or b == c or a == c:
    #    return "Isosceles triangle "
   # else:
    #    return "Scalene triangle "
#a = float(input("Enter side a: "))
#b = float(input("Enter side b: "))
#c = float(input("Enter side c: "))
#print(triangle_type(a, b, c))

#Q5
#Write a Python program that evaluates the strength of a password based on its length and character composition,The program should categorize the password as "Weak", "Moderate", or "Strong".
#import re
#def password_strength(password):
 #   length = len(password)
  #  has_lower = re.search(r"[a-z]", password)
   # has_upper = re.search(r"[A-Z]", password)
   # has_digit = re.search(r"\d", password)
   # has_special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)
   # if length < 6 or (not has_lower and not has_upper and not has_digit):
    #    return "Weak"
   # elif length >= 6 and has_lower and (has_upper or has_digit):
    #    if has_special and length >= 8:
     #       return "Strong"
      #  else:
       #     return "Moderate"
   # else:
    #    return "Weak"
#password = input("Enter your password: ")
#print(f"Password strength: {password_strength(password)}")

#Q6
# Factorial Calculation: Write a Python program to calculate the factorial of a given number using a for loop.
#def factorial(n):
 #   if n < 0:
  #      return "Factorial not defined for negative numbers "
   # result = 1
   # for i in range(1, n + 1):
    #    result *= i
   # return result
#num = int(input("Enter a number: "))
#print(f"The factorial of {num} is: {factorial(num)}")

#Q7
#Write a Python program that prints the multiplication table for a given number up to 10.
#num = int(input("Enter a number to print its multiplication table: "))
#print(f"\nMultiplication Table for {num}:\n")
#for i in range(1, 11):
 #   print(f"{num} x {i} = {num * i}")

#Q8
#Write a Python program that takes a string as input and prints the reversed string using a for loop.
#text = input("Enter a string: ")
#reversed_text = ""
#for i in range(len(text) - 1, -1, -1):
 #   reversed_text += text[i]
#print(f"Reversed string: {reversed_text}")

#Q9
#Write a Python program that counts the number of vowels in a given string using a for loop.
#text = input("Enter a string: ")
#vowel_count = 0
#vowels = "aeiouAEIOU"
#for char in text:
 #   if char in vowels:
  #      vowel_count += 1
#print(f"Number of vowels in the string: {vowel_count}")

#Q10
#Pattern Printing: Write a Python program that prints a pattern of stars (*) in the right-angled triangle formate for a given n:
#n = int(input("Enter the number of rows: "))
#for i in range(1, n + 1):
 #   print("* " * i)

#Q11
#Consider the dictionary marks_dict ={ "Mathematics": 95, "English": 88, "Science": 92, "History": 85, "Geography": 90 }Write a program to find total marks.
marks_dict = {
    "Mathematics": 95,
    "English": 88,
    "Science": 92,
    "History": 85,
    "Geography": 90
}
total_marks = sum(marks_dict.values())
print(f"Total marks: {total_marks}")



