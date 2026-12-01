# Problem 1: Science Club Supply Organizer
print("Science Club Supply Organizer")
supplies = ["Glue", "Scissors", "Paper"]
print("Original Supplies:")
print(supplies)

supplies.append("Tape")
print("After Adding Tape:")
print(supplies)

supplies.insert(1, "Markers")
print("After Inserting Markers:")
print(supplies)

supplies.remove("Glue")
print("After Removing Glue:")
print(supplies)

print("Total Supplies:", len(supplies))
print()
# Problem 2: Classroom Attendance Counter
print("Classroom Attendance Counter")
attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]

for i in range(len(attendance)):
  print("Student " + str(i + 1) + ": " + attendance[i])

print()
print("Attendance Summary")
print("Total Students:", len(attendance))
print("Present:", attendance.count("Present"))
print("Absent:", attendance.count("Absent"))
