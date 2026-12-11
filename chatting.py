import random
import dailymotivation

#Welcome part
print("Hello! Welcome to the Happiness Bot! I am here to help you find happiness and positivity in your life. Let's get started!")
name = str(input("Please, enter your name here: "))
age = int(input("Please, enter your age here: "))
user = {"name": name, "age": age}
print(f"Nice to meet you, {user['name']}! You are {user['age']} years old. Let's explore some ways to boost your happiness and positivity!")

#Days routine
def day (day):
    while day <= 31:
        if day == 1:
            print("Let`s create your very first \"Happiness list\" for the month! Write down 3 things that made you happy and brought positivity to your life today.")
        elif 1<day<=31:
            print(f"Day {day}: Let`s create your happiness list for today.")
        user[day] = input("Today, I am grateful for... ")
        list(user[day])
        print(f"I am glad to know that you are becoming happier every day! Today you are grateful for: {user[day]}. Keep up the good work!")
        print(random.choice(dailymotivation.motivational_quotes))
        day += 1
day(1)
if day == 31:
    print("Congratulations! You have completed your happiness journey for the month! Keep practicing gratitude and positivity every day to maintain your happiness and well-being. Remember, happiness is a journey, not a destination. Keep up the good work!")

print("This month you were grateful for: ")
for i in range(1, 32):
    if i in user:
        print(f"- {user[i]}")

print("Thank you for using the Happiness Bot! I hope you found it helpful and inspiring. Remember to keep practicing gratitude and positivity every day to maintain your happiness and well-being. Have a great day!")
