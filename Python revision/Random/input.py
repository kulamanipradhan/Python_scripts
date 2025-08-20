# try:
#     name, age = input("Enter your name and age separated by a comma: ").split(",")
# except:
#     print("\033[91mInput in the specified format\033[0m")  # Red color
# else:
#     print(f"My name is {name} and my age is {age}")

# y = True
# while y == True:
#   x = input("Enter a number:")
#   try:
#     x = float(x);
#     y = False
#   except: 
#     print("Wrong input, please try again.")

# print("Thank you!")

y = True
while y== True:
    num = input("Enter a number")
    try:
        x = float(num)
        y= False
    except:
        print("Wrong, Input should be a Number")
print('thank you')