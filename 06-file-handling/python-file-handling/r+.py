make_pizza = open("make_pizza.txt", "r+")
print(make_pizza.read())
make_pizza.write("\n I also love pepperoni pizza",)   
make_pizza.close()

