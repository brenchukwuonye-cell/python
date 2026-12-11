print("My Daily Routine:")
print("1. Wake up & get ready")
print("2. Study / Coding practice")
print("3. Dinner & relax")

activity_name = "Coding practice"
minutes_per_day = 30
days_per_week = 7

weekly_minutes = minutes_per_day * days_per_week
weekly_hours = weekly_minutes / 60

print(f"\nActivity: {activity_name}")
print(f"Total time per week: {weekly_minutes} minutes ({weekly_hours:.1f} hours)")
