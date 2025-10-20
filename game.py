from word import Word
from gallows import Gallows

def game(words):
    
    def choose_difficult():
        print("Выберите уровень сложности от 1 до 4")
        difficult = int(input())
        if difficult not in [1,2,3,4]:
            choose_difficult()
        return difficult
    
    def draw(word,gallows,mistakes, difficult):
        print(gallows.draw(mistakes = mistakes))
        print(word.draw())
        print("Использованные буквы: " , *usedLetters)
        print(f"Количество ошибок: {mistakes}")
    
    difficult = choose_difficult()
    mistakes = 0
    word = Word(words=words)
    gallows = Gallows(difficult = difficult)
    usedLetters = []
    draw(word = word, gallows = gallows, mistakes = mistakes, difficult = difficult)
    while mistakes*difficult<10:
        letter = input("Введите букву: ").lower()
        if len(letter)==1 and letter not in usedLetters and letter in 'йцукенгшщзхъфывапролджэячсмитьбю':
            usedLetters.append(letter)
            if word.checkLetter(letter = letter):
                draw(word = word, gallows = gallows, mistakes = mistakes, difficult = difficult)
            else:
                mistakes += 1
                if mistakes*difficult >= 10:
                    print(f"Ты проиграл(\nЗагаданное слово: {word.word}")
                    break
                draw(word = word, gallows = gallows, mistakes = mistakes, difficult = difficult) 
            
            if word.checkEmptyLetters():
                print('ТЫ ВЫЙГРАЛ!!!')
                break
        else: print("Введите одну букву русского алфавита")