homework_time = int(input("How many minutes of homework do you have today? "))
free_time = int(input("How many minutes of free time do you have today? "))

print("\n--- Your Daily Activity Plan ---")

if homework_time == 0:
    print("No homework today! Spend your", free_time, "minutes relaxing or playing outside.")
elif homework_time > free_time:
    print("Heavy study day! Focus on your", homework_time, "minutes of homework first.")
    print("Save your remaining", free_time, "minutes for a quick break.")
else:
    print("Balanced day! Knock out your", homework_time, "minutes of homework first.")
    print("Then enjoy a full", free_time, "minutes of free time!")
