
file_name = "Shopping List"


file = open("Shopping List" , "w")


file.write("Eggs\n")
file.write("Wheat\n")
file.write("Rice\n")
file.write("Panner\n")
file.write("Milk\n")

file.close()


file = open("Shopping List" , "r")

content = file.read()
print(content)

file.close()


file = open("Shopping List" , "a")

file.write("Juice\n")
file.write("Chicken\n")
file.write("Malobar Parota\n")

file.close()


file = open ("Shopping List" , "r")

contenta = file.read()

print(contenta)

file.close()
