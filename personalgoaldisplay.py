user_name = input("What is your name? ")
main_goal = input("What is your main goal? ")
target_days = input("How many days will this take? ")

print("\n--- Personal Goal Plan ---")
print("Name:", user_name, "| Goal:", main_goal)
print("Timeline:", end=" ")
print(target_days, "days\n")

import keyword
print("Python reserved keywords:")
print(keyword.kwlist)
