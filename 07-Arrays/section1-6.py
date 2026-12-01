# ###
# # Returns the name of the day of the week for a given day number (1-Monday ... 7-Sunday)
# #
# def weekday(n):
     
#      weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
#      return weekdays[n-1]

# print(weekday(7))


# ...
# ...   
###
# Prints shopping list
#
# shopping_list = [
#    "milk", "bread", "eggs", "butter", "cheese",
#    "tomatoes", "potatoes", "carrots", "onions", "garlic"
# ]
# for item in shopping_list:
#    print(item)

# computer_games = [
#    "Minecraft", "Fortnite", "Cyberpunk 2077", "The Witcher 3",
#    "League of Legends", "Valorant", "Grand Theft Auto V", 
#    "Elden Ring", "Apex Legends", "Call of Duty: Warzone"
# ]
# computer_games.sort()
# i = 0
# while i< len(computer_games):
    
#     print(i+1, computer_games[i])
#     i+=1
###
# Prints vehicle registration numbers from Krakow
#
# polish_license_plates = [
#    'KR5233F', 'PO6987E', 'KR16179', 'BI7192L', 'KK12255',
#    'WA7930T', 'SK6922I', 'KK61108', 'KR90538', 'BI8052Q',
#    'KK54985', 'LU4864U'
# ]
# counter = 1
# for car_number in polish_license_plates:
#    if car_number[0:2] == 'KR' or car_number[0:2] == 'KK':
#       print(counter, car_number)
#       counter += 1


###
# Prints test statistics
#
test_results = [
   False, True, False, True, True,
   True, True, False, True, True,
   False, True, True, True, False
]

number_questions = 0
for item in test_results:
    number_questions +=1

print(f"Number of questions: {number_questions}")

correct = 0
for item in test_results:
    if item == True:
        correct +=1
print(f'Number of correct answers: {correct}')

incorrect = number_questions - correct
print(f'Incorrect answers: {incorrect}')

percentage = (correct * 100) / number_questions
print(f'Percenatge of correct: {percentage}')