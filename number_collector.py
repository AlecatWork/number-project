#number_collector.py - handles bad input

try:
    number_1 = int(input("Enter number 1: "))

except ValueError:
    print("That's not a valid number. Using 0 instead")
    number_1 = 0 # Turns any invalid input into 0


try:
    number_2 = int(input("Enter number 2: "))
except ValueError:
    print("That's not a valid number. Using 0 instead")
    number_2 = 0


try:
    number_3 = int(input("Enter number 3: "))
except ValueError: 
    print("That's not a valid number. Using 0 instead")
    number_3 = 0

# calculate the sum of the numbers
sum = number_1 + number_2 + number_3

# calculate the average of the numbers 
average = float(sum / 3) 

# display results 
print(f"Your numbers: {number_1}, {number_2}, {number_3}")
print(f"Sum: {sum}")
print(f"Average: {average:.2f}")
