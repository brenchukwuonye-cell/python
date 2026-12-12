temperature = int(input("Enter today's temperature in Celsius: "))
if temperature < 20:
 outfit = "jacket"
 print("its cold today")
 print("wear a", outfit)
else:
 outfit = "t-shirt"
 print("Its warm today")
 print("wear a", outfit)

is_raining = input("is it raining today? (yes/no): ")
if is_raining == "yes":
 print("Bring an umbrella!")

wind_speed = int(input("Enter the wind speed in km/h: "))

if wind_speed > 30:
 needs_windbreaker = "yes"
 print("its windy today")
 print("Wear a windbreaker needed over your", outfit)
else:
 needs_windbreaker = "no"
 print("its calm today")
 print("No windbreaker needed over your", outfit)

has_puddles = input("Are there puddles on the ground? (Yes/no): ")

if has_puddles == "yes":
 shoes = "boots"
 print("The ground is wet")
 print("wear", shoes)
else:
 shoes = "sneakers"
 print("The ground is dry")
 print("wear", shoes)

print("")
print("Weather check complete!")

print("==== WEATHER OUTFIT PICKER ====")
print("Temperature:", temperature)
print("Outfit chosen:", outfit)
print("Raining:", is_raining)
print("Windbreaker needed:", needs_windbreaker)
print("Shoes chosen", shoes)
print("================================")