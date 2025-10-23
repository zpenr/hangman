import word
import gallows
import random
from words import NOUNS
import math

def choose_difficult():
    print("Выберите уровень сложности от 1 до 4")
    difficult = int(input())
    if difficult not in [1,2,3,4]:
        choose_difficult()
    return difficult

def draw_gallows(stages = gallows.stages, stage):
    if stage>=max(stages.keys()):
        return stages[max(stages.keys())]
    return stages[stage]

def draw_word(guessed_letters):
    return ''.join(guessed_letters)

def draw(guessed_letters,usedLetters, mistakes, max_mistakes, stage):
    print(draw_gallows(stage = stage))
    print(draw_word(guessed_letters = guessed_letters))
    print("Использованные буквы: " , *usedLetters)
    print(f"Количество ошибок: {mistakes}")


def is_guessed(guessed_letters):
    return '_' not in guessed_letters

def is_won(guessed_letters):
    if is_guessed(guessed_letters  = guessed_letters):
        return 1
    else: return 0

def is_lose(mistakes, max_mistakes):
    if mistakes>= max_mistakes:
        return 1
    else: return 0

def validate_letter(letter, usedLetters):
    if len(letter)==1 and letter in 'йцукенгшщзхъфывапролджэячсмитьбю':
        if letter not in usedLetters:
            return 1
        else: 
            print("Вы уже вводили эту букву, введите другую пожалуйста")
            return 2
    else: 
        print("Введите одну букву русского алфавита")
        return 0

def update_guessed_letters(guessed_letters, guess_letter, indexes_of_guess_letter):
    for guess_letter_index in indexes_of_guess_letter:
        guessed_letters[guess_letter_index] = guess_letter

def check_letter_in_word(word,letter):
    word_lenght = len(word)
    indexes_of_guess_letter = []
    for i in range(word_lenght):
        if word[i] == letter:
            indexes_of_guess_letter.append(i)
    return indexes_of_guess_letter     

def calc_max_mistakes(difficult):
    stages = len(gallows.stages)
    return math.round(stages/difficult)

def game():
    mistakes = 0
    stage = 0
    word = random.choice(NOUNS)
    usedLetters = set()
    lenght = len(word)
    guessed_letters = ['_' for i in range(lenght)]
    max_mistakes = calc_max_mistakes(difficult = choose_difficult())
    stages_step =  math.round(stages/difficult)
    draw(guessed_letters = guessed_letters, usedLetters = usedLetters, mistakes = mistakes, max_mistakes = max_mistakes, stage = stage)
    while mistakes<max_mistakes:
        letter = input("Введите букву: ").lower()
        while validate_letter(letter = letter, usedLetters = usedLetters) != 1:
            letter = input("Введите букву: ").lower()
        usedLetters.add(letter)
        indexes_of_guess_letter = check_letter_in_word(word = word, letter = letter)
        if len(indexes_of_guess_letter) != 0:
            update_guessed_letters(guessed_letters = guessed_letters, guess_letter = letter, indexes_of_guess_letter = indexes_of_guess_letter)
            draw(guessed_letters = guessed_letters, usedLetters = usedLetters, mistakes = mistakes, max_mistakes = max_mistakes, stage = stage)
            if is_won(guessed_letters = guessed_letters):
                print('ТЫ ВЫЙГРАЛ!!!')
                break
        else:
            mistakes += 1
            if is_lose(mistakes = mistakes, max_mistakes = max_mistakes):
                print(f"Ты проиграл(\nЗагаданное слово: {word}")
                break
            draw(guessed_letters = guessed_letters, usedLetters = usedLetters, mistakes = mistakes, max_mistakes = max_mistakes, stage = stage) 
            