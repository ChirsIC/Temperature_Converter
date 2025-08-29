'''
user_text = input("Enter some text:")

print("You entered:", user_text)

first_name= input("Enter your first name: ")
last_name = input("Enter your last name: ")

first_num_str= input("Enter a number: ")
second_num_str= input("Enter a number: ")

print("First number is: ", first_num_str)
print("Second number is: ", second_num_str)

first_num= float(first_num_str)
second_num= float(second_num_str)

print("Double the First Number: ", first_num *2)
print("The numbers add up to: ", first_num + second_num)

my_boolean= True
my_other_boolean= False

my_nothing= None
print(my_nothing)
print()
print("Unicorn")
'''
#Ignore everything above-----------------------------------------------------------------------------------------------

# Temperature Converter Program
# Your Name: Christopher Irigoyen-Carrasco
# Date: 08/29/2025

# Print a welcome message
print("=== Temperature Converter ===")
print("Convert Celsius to Fahrenheit")
print()

# TODO: Calculate Fahrenheit
# Formula: F = C × 9/5 + 32

# TODO: Display the result
# Show both the Celsius and Fahrenheit values

c= input("Enter Temperature in Celsius: ")
c= float(c)
f= c * 9/5 + 32

print("Temperature in Fahrenheit: ", (f))
print( "Temperature in Celsius: ", (c))
print()
print("Degrees Celsius = ", f, "Degrees Fahrenheit")
print()
print(str(c) + " Degrees Celsius = " + str(f) + " Degrees Fahrenheit")
print()
print()
print()
f2 = input("Enter Fahrenheit: ")
f2= float(f2)
c2= (f2 -32) * 5/9
print()
print ("Temperature in Fahrenheit: ", (f2))
print( "Temperature in Celsius: ", (c2))
print()
print("Degrees Celsius = ", f2, "Degrees Fahrenheit")
print()
print(str(f2) + " Degrees Fahrenheit = " + str(c2) + " Degrees Celsius")
print()
print("Thank you for using the Temperature Converter")