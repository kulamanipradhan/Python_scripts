for step in range(10,100,10):
    print(step)
print("\nAnother Example to loop over a list using range")

port_lists = [21, 22, 23, 25, 53, 80, 443, 3306, 8080, 9002, 27017]

for port in range(len(port_lists)):
    print(port_lists[port])

