age = int(input("Enter your age: "))
can_swim = input("Can you swim? (yes/no): ").lower() == "yes"
has_adult = input("Are you with an adult? (yes/no): ").lower() == "yes"

if age >= 12 and can_swim:
    print("You can enter the deep pool.")
elif (age >= 5 and can_swim) or has_adult:
    print("You can use the shallow end.")
else:
    print("Entry restricted. Please check in with the lifeguard.")

if not can_swim:
    print("Lifeguard reminder: You must wear a floatation vest at all times!")
