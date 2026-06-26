import random
from collections import Counter
words=['apple', 'fighting', 'running', 'banana', 'pineapple']

stages = [
'''
  -----
  |   |
      |
      |
      |
      |
---------
''',
'''
  -----
  |   |
  O   |
      |
      |
      |
---------
''',
'''
  -----
  |   |
  O   |
  |   |
      |
      |
---------
''',
'''
  -----
  |   |
  O   |
 /|   |
      |
      |
---------
''',
'''
  -----
  |   |
  O   |
 /|\\  |
      |
      |
---------
''',
'''
  -----
  |   |
  O   |
 /|\\  |
 /    |
      |
---------
''',
'''
  -----
  |   |
  O   |
 /|\\  |
 / \\  |
      |
---------
'''
]

rand_word = random.choice(words)

max_chances = len(rand_word)
wrong_guesses = 0
letterguessed = ''

"""
lenword = len(rand_word) #length of word for example 8
intlenword = int(lenword)
print(len(rand_word))
for intlenword in rand_word:
    if intlenword == len(rand_word):
        print(rand_word[0])
        intlenword -=1
        lenword -= 1 
    '''elif (intlenword - 1) == len(rand_word):
        print(rand_word[intlenword[-1]])
'''
"""

for _ in rand_word:
    print('_', end=' ')
print()

while wrong_guesses < max_chances:
    user_guess = input("enter a letter: ").lower()
    if not user_guess.isalpha():
        print("Please Enter only a letter: ")

    elif len(user_guess)>1:
        print("Enter only one letter: ")

    elif user_guess in letterguessed:
        print('You already guessed that letter!')
        continue
    if user_guess in rand_word:
        letterguessed += user_guess * rand_word.count(user_guess)
    else:
        wrong_guesses += 1
        print(stages[wrong_guesses])
    for char in rand_word:
        if char in letterguessed:
            print(char, end=' ')
        else:
            print('_', end=' ')

    if Counter(letterguessed) == Counter(rand_word):
        print("\nCongratulations! You guessed the word:", rand_word)
        break

    if wrong_guesses == max_chances:
        print('\nYou lost! The word was:', rand_word)


 

