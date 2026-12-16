a = int(input("Enter first number :"))
b = int(input("Enter second number:"))
print ("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = int(input("Enter your choice from above mentioned operations:"))
if choice == 1:
	print("Sum = ", a+b)
elif choice == 2:
	print("Difference = ", a-b)
elif choice == 3:
	print("Product = ", a*b)
elif choice == 4:
	if b != 0 :
		print("Division = ", a/b)
	else :
		print("Division by 0 is not possible")
else :
	print("Invalid choice entered")
	
