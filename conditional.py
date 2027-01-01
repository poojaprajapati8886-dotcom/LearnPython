# 1. Write a Python program to find person is eligible for voting or not.

# age=int(input("Enter your age:"))
# if age >= 18:
#     print("Your are eligible")
# else:
#     print("your are not eligible")

# 2. Write a Python program to find number is even or odd.

# y=int(input("Enter any Number:"))
# if (y % 2==0):
#     print("Number is even")
# else:
#     print("Number is odd")

# 3. Write a program to check whether a given number is divisible by 5 or not.

# div=int(input("Enter Any Number:"))
# if (div %5 ==0):
#     print("divisible by 5")
# else:
    # print("divisible are not by 5")


# 4. Write a Python program to find number is positive, negative or zero.

# num=int(input("Enter Any Number:"))
# if num > 0:
#     print("Number is positive")
# elif num < 0:
#     print("Number is negative")
# else:
#     print("Number is zero")




# 10. Write a Python to find out minimum from 3 numbers using nested if.[Maximum]

# a= int(input("Enter any Number 1:"))
# b= int(input("Enter any Number 2:"))
# c= int(input("Enter any Number 3:"))

# if a>b:
#     if a>c:
#         print(f"Max Num:{a} ")

# else:
#     (print(f"max num:{c}"))

# if b>c:
#     print(f"Max Num:{b}")

# else:print(f"max num:{c}")

# # [Minimum]

# a=int(input("Enter Any Number 1:"))
# b= int(input("Enter Any Number 2:"))
# c= int(input("Enter Any Number 3:"))

# if a<b:
#     if a<c:
#         print(f"min Num:{a} ")

#     else:
#         print(f"Min num:{c}")
# else:
#     if b<c:
#         print(f"Min Num:{b}")
#     else:
#         print(f"min num:{c}")

# 11. Write a Python program to calculate a person's using their weight (in kilograms) and height (in centimeter). Based on the calculated BMI value, display the person's weight category according to the following ranges:
# <18.5 →Underweight
# 18.5 ≤ BMI < 25 → Normal Weight
# 25 ≤ BMI < 30 → Overweight
# 30 ≤ BMI < 35 → Obese (Class I)
# 35 ≤ BMI < 40 → Obese (Class II)
# # BMI ≥ 40 → Extreme Obesity (Class III)

weight= int(input("Enter your weight(kg):"))
height= int(input("Enter your height(cm):"))

height_cm= height/100 
Bmi=weight/height_cm * height_cm

print(f"Your Bmi is:{Bmi}")

if Bmi <18.5:
    print("Underweight")
elif Bmi <30:
    print("Overweight")
elif Bmi <35:
    print("Obese (Class II)") 
elif Bmi >40:
    print("Obese (Class II)") 
elif Bmi <40:
    print(" Extreme Obesity (Class III)")






