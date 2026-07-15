import random

answer = random.randint(1,100)
guess_num = 0

while True:
    try:
        guess = int(input('Guess a number between 1-100: '))

        if guess == answer:
            break
        elif guess > answer:
            print('That number is too high. Try again.')
        else:
            print('That number is too low. Try again.')

        guess_num += 1
    except ValueError:
        print('Invalid input. Please try again.')
    except:
        print('An error has occurred. Please try again.')

print(f'\nYou are correct! The answer was {answer}.')
print(f'You guessed incorrectly {guess_num} times.')
