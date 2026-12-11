member_name = "Brendan"
club_name = "Coding Club"
member_id = 10482
grade_level = 9
is_active = True

print(type(member_name))
print(type(member_id))
print(type(is_active))

id_text = str(member_id)
grade_text = str(grade_level)
active_text = str(is_active)

badge_code = club_name[:3].upper() + "-" + id_text[-3:]

badge_header = "=== " + club_name + " Member Badge ==="
member_line = "Name: " + member_name + " (Grade " + grade_text + ")"
code_line = "Badge Code: " + badge_code + " | Active: " + active_text

print("\n" + badge_header)
print(member_line)
print(code_line)
