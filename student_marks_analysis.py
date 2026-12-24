
# Program 2: Student Marks Analysis

names = []
marks = []

for i in range(10):
    name = input(f"Enter name of student {i + 1}: ")

    while True:
        try:
            score = float(input(f"Enter marks for {name}: "))

            if 0 <= score <= 100:
                names.append(name)
                marks.append(score)
                break
            else:
                print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

print("\n--- Class Result ---")

print("Topper(s):")
for i in range(10):
    if marks[i] == highest:
        print(names[i], "-", marks[i])

print("Lowest scorer(s):")
for i in range(10):
    if marks[i] == lowest:
        print(names[i], "-", marks[i])

print("Class average:", round(average, 2))

above_average = 0
for score in marks:
    if score > average:
        above_average += 1

print("Students scoring above average:", above_average)
