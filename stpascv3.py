import random

CHOICES = ['stone', 'paper', 'scissor']
# Each key beats the value it points to.
BEATS = {'stone': 'scissor', 'paper': 'stone', 'scissor': 'paper'}

score = 0
computer_score = 0
total = 0
draw = 0

name = input('what is your name:  ').strip().lower()

if name != '':
    print(f'{name}! welcome to game. In this game you have to choose either stone or scissor or paper.')
    print("Type 'exit' to stop and see your results.")
    while True:
        computer = random.choice(CHOICES)
        player = input('It is your turn to choose. What have you chosen: ').strip().lower()

        if player == 'exit':
            if total == 0:
                print('NO GAME PLAYED.')
            else:
                print('\n--------:THE ACCURACY:-------')
                print(f'the score is {score}.')
                print(f'draws: {draw}.')
                print(f'the score of computer is: {computer_score}.')
                print(f'total: {total}.')
                print(f'{name}! accuracy is: {score / total * 100:.1f}%')
                print(f'Computer accuracy: {computer_score / total * 100:.1f}%')
                if score > computer_score:
                    print(f'RESULT- {name} you are the winner.')
                elif computer_score > score:
                    print('RESULT- Computer is the winner.')
                else:
                    print('RESULT- It is a draw.')
            print('thanks for playing it.')
            break

        if player not in CHOICES:
            # A wrong input is not a played game, so it is not counted in total.
            print('ERROR')
            print('PLEASE CHECK YOUR SPELLING: stone, paper or scissor.')
            again = input('Do you want to play more (yes/no): ').strip().lower()
            if again != 'yes':
                print('THANKS FOR PLAYING THE GAME.')
                print(f'Your score is {score}.')
                break
            continue

        print(f'Computer choice: {computer}')
        total += 1
        if player == computer:
            print('DRAW.')
            draw += 1
        elif BEATS[player] == computer:
            print('YOU WIN.')
            score += 1
        else:
            print('YOU LOSE.')
            computer_score += 1
else:
    print('ENTER YOUR NAME FIRST FROM NEXT TIME.')
