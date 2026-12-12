
import datetime
import random
import dailymotivation

# Welcome part
print("Hello! Welcome to the Happiness Bot! I am here to help you find happiness and positivity in your life. Let's get started!")
name = input("Please, enter your name here: ").strip()

while True:
    try:
        age = int(input("Please, enter your age here: "))
        if age < 0:
            raise ValueError
        break
    except ValueError:
        print("Please enter a valid, non-negative age.")

user = {"name": name, "age": age}
print(f"Nice to meet you, {user['name']}! You are {user['age']} years old. Let's explore some ways to boost your happiness and positivity!")

# Days routine
# Determine the actual number of days in the current month.
today = datetime.date.today()
if today.month == 12:
    next_month = datetime.date(today.year + 1, 1, 1)
else:
    next_month = datetime.date(today.year, today.month + 1, 1)

last_day = (next_month - datetime.timedelta(days=1)).day

for day_number in range(today.day, last_day + 1):
    if day_number == 1:
        print("Let's create your very first \"Happiness list\" for the month! Write down 3 things that made you happy and brought positivity to your life today.")
    else:
        print(f"Day {day_number}: Let's create your happiness list for today.")

    gratitude = input("Today, I am grateful for... ").strip()
    user[day_number] = gratitude
    print(f"I am glad to know that you are becoming happier every day! Today you are grateful for: {gratitude}. Keep up the good work!")
    print(random.choice(dailymotivation.motivational_quotes))

print("Congratulations! You have completed your happiness journey for the month! Keep practicing gratitude and positivity every day to maintain your happiness and well-being. Remember, happiness is a journey, not a destination. Keep up the good work!")

print("This month you were grateful for:")
for day_number in range(today.day, last_day + 1):
    gratitude = user.get(day_number)
    if gratitude:
        print(f"- {gratitude}")

print("Thank you for using the Happiness Bot! I hope you found it helpful and inspiring. Remember to keep practicing gratitude and positivity every day to maintain your happiness and well-being. Have a great day!")
