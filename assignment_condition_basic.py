math = float(input("Math: "))
science = float(input("Science: "))
history = float(input("History: "))
geography = float(input("Geography: "))
english = float(input("English: "))

# Pass/Fail for each subject
if math >= 50:
    print("Math Pass")
else:
    print("Math Fail")

if science >= 50:
    print("Science Pass")
else:
    print("Science Fail")

if history >= 50:
    print("History Pass")
else:
    print("History Fail")

if geography >= 50:
    print("Geography Pass")
else:
    print("Geography Fail")

if english >= 50:
    print("English Pass")
else:
    print("English Fail")

# Average calculation
total = math + science + history + geography + english
average = total / 5

print("Average:", average)

# Grade check (NO elif, NO nesting → separate if statements)
if average >= 85:
    print("Grade: Excellent")

if average >= 75 and average < 85:
    print("Grade: Very Good")

if average >= 65 and average < 75:
    print("Grade: Good")

if average >= 50 and average < 65:
    print("Grade: Pass")

if average < 50:
    print("Grade: Fail")

# Competition rule
competition = (average >= 85 and math >= 80) or (average < 85 and math >= 90)
print("Competition:", competition)