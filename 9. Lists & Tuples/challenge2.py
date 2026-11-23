# Challenge:
# Take n students, each stored as [name, marks], into a list of lists. Then produce:
# • The top 3 and bottom 3 students by marks
# • Students above and below the class average
# • The full leaderboard sorted from highest to lowest

# Example:

# Leaderboard:
# 1. Neha    - 95
# 2. Arjun   - 88
# 3. Sara    - 76
# ...
# Class average: 79.5
# Above average: Neha, Arjun
# Below average: Sara, ...

# Hint: sorted(students, key=lambda s: s[1], reverse=True) sorts by marks.

# Solution:
def generate_leaderboard(students: list[list]):
  if not students:
    print("No student data available.")
    return

  leaderboard = sorted(students, key=lambda s: s[1], reverse=True)

  print("\nLeaderBoard:")
  for rank, student in enumerate(leaderboard, start=1):
    name = student[0]
    marks = student[1]
    print(f"{rank}. {name:<8} - {marks}")

  top_3 = []
  for student in leaderboard[:3]:
    top_3.append(student[0])

  bottom_3 = []
  for student in leaderboard[-3:]:
    bottom_3.append(student[0])

  print(f"\nTop 3: {', '.join(top_3)}")
  print(f"\nBottom 3: {', '.join(bottom_3)}")

  total_marks = 0.0
  for student in students:
    total_marks += student[1]
  class_avg = total_marks / len(students)
  print(f"\nClass average: {class_avg:.1f}")

  above_avg: list[str] = []
  below_avg: list[str] = []

  for student in leaderboard:
    if student[1] > class_avg:
      above_avg.append(student[0])
    elif student[1] < class_avg:
      below_avg.append(student[0])

  print(f"Above average: {', '.join(above_avg) if above_avg else 'None'}")
  print(f"Below average: {', '.join(below_avg) if below_avg else 'None'}")

n = int(input("Enter number of students:"))
students = []

for i in range(1, n+1):
  name = input(f"Enter name of student {i}: ")
  marks = int(input(f"Enter marks of student {name}: "))
  students.append([name, marks])

generate_leaderboard(students)
