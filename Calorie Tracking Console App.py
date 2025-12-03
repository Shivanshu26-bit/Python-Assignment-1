#Name - SHIVANSHU  SHUKLA
#Rollno. - 2501060131
#Course - Programming for Problem Solving using Python
#Program - BCA (AI & DS)

print('''Welcome to this colorie tracker!!
You can use this program to Track you daily colories.''')

amount = int(input('How many meals do you want to record? '))

meal = []
calorie = []

for i in range(amount):
    meal_name = input('Enter the meal name : ')
    meal.append(meal_name)
    cal_am = int(input('Enter the calorie ingested through this meal : '))
    calorie.append(cal_am)

total_meals = len(meal)
total_calorie = sum(calorie)
average_calorie = total_calorie / total_meals

calorie_target = int(input('Enter your calorie target for a day : '))
calorie_difference = total_calorie - calorie_target

if calorie_difference > 0:
    print('YOU HAVE EXCEEDED YOUR DAILY CALORIE LIMIT!!!')
else:
    print('''All the calculations were successful
          YOU ARE WITHIN YOUR DAILY CALORIE LIMIT''')
    
###OUTPUT###

print('MEAL NAME \tCALORIES')
print('------------------------')

for i in range(total_meals):
    print(f'{meal[i]:<15}\t{calorie[i]}')

    print('\nTotal:\t\t', total_calorie)
    print('Average:\t', f'{average_calorie:.2f}')