team_alpha = 45
team_beta = 52
team_gamma = 38
last_week_total = 120

total_points = team_alpha + team_beta + team_gamma
average_points = total_points / 3

stars_per_box = 10
full_boxes = total_points // stars_per_box
leftover_stars = total_points % stars_per_box

beat_last_week = total_points > last_week_total
same_as_last_week = total_points == last_week_total

bonus_points = 15
total_points += bonus_points
total_points -= 5

print("Total team points:", total_points)
print("Average points per team:", round(average_points, 1))
print("Full star boxes:", full_boxes, "| Leftover stars:", leftover_stars)
print("Beat last week's score?", beat_last_week)
print("Tied last week's score?", same_as_last_week)
