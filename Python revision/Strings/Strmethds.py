words = " hey this is your hacker "
print(words[5:])
print(words.strip())

a = "Hello, World!"
print(a.split(",")) # returns ['Hello', ' World!']

print(a.replace("H","N"))

#format strings

age = 23

senformat = f"This is my age {age}"
print(senformat)


txt = "hello, and welcome to my world."

x = txt.capitalize()
print(txt.encode())

print (x)
#capitalize
#center 
#casefold
#count
#endswith
#find 
#format_map
myvar = {"name" : "Jane", "age" : 36}
txt = "Happy birthday {name} you are now on level {age}!"
print(txt.format_map(myvar))
print(txt.find("and"))