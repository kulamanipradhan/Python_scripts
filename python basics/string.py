firstname ="alexendar"
lastname ='''pradhan'''
nickname = 'alex'

address =""" oxford lane london,
pin:100050"""

print(len(address))

print("Postal adress")

print(firstname + lastname)
print("hello ",nickname)
print(address)
pi = 3.14   # text = 'The value of pi is ' + pi      ## NO, does not work 
text = 'The value of pi is '  + str(pi)  ## need specifically to convert number to str type to print
print(text)