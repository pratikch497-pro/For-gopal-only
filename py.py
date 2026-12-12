import random

print('''Welcome to the Quick Binary revision.
It will help you practise converting between decimal and binary.
------ All The Best ------
Instructions:
a. If you type exit, the quiz will stop.
b. There are two options for revision:
    1. decimal to binary
    2. binary to decimal''')

choice = input('What do you want to solve (1 or 2): ').strip()
while choice not in ('1', '2'):
    choice = input('Please type 1 or 2: ').strip()

while True:
    try:
        total_wanted = int(input('How many questions do you want to solve: '))
        break
    except ValueError:
        print('Please enter a whole number.')

score = 0
total_question = 0

while total_question < total_wanted:
    r = random.randint(0, 100)
    if choice == '1':
        print(f'Convert {r} into binary.')
        answer = input('Enter the binary number: ').strip()
        correct = bin(r)[2:]
    else:
        print(f'Convert {bin(r)[2:]} into decimal.')
        answer = input('Enter the decimal number: ').strip()
        correct = str(r)

    if answer == 'exit':
        break

    total_question += 1
    if answer == correct:
        print('You are right. KEEP IT UP....')
        score += 1
    else:
        print(f'You are incorrect. The actual answer is {correct}')

print(f'''
Final report
score = {score}
total questions = {total_question}
wrong answers = {total_question - score}
right answers = {score}
Thank you, binary ninja.''')
print('Program over... Run it again.....')
