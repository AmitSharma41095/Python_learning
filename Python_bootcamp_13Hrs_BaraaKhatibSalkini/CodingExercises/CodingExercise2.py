# Swap values with variables
# A small factory runs three shifts, and the same three people rotate every week. 
# The shift planner wants a script that moves everyone to the next shift and prints next week's plan.

# What you get in the starter code:
# morning_shift: the person on the morning shift this week
# evening_shift: the person on the evening shift this week
# night_shift: the person on the night shift this week

# Your task:
# Move everyone to the next shift. The morning person moves to the evening, the evening person to the night, and the night person to the morning.
# After your code, morning_shift, evening_shift and night_shift hold the people for next week.
# Print the plan for next week exactly like the example.
# The tests also try other values, so build every result from the given variables.

# The tests also try other names here, so keep these three lines.
morning_shift = "Maria"
evening_shift = "Max"
night_shift = "Sam"

# Your code below: move everyone to the next shift, then print next week's plan.
temp = night_shift
night_shift = evening_shift
evening_shift = morning_shift
morning_shift = temp
print("Morning:",morning_shift)
print("Evening:",evening_shift)
print("Night:",night_shift)