from word import Word
from gallows import Gallows
from game import game
from words import NOUNS

def main():
    words = NOUNS
    while True:
        try: 
            print("""Добро пожаловать в игру hangman
    1 - выйти       2 - начать новую игру""")
            start = int(input())
            if start==2:
                game(words=NOUNS) 
                print('='*30)     
            else: break 
        except: 
            print("Вы ввели неверное значение")
    


if __name__ == '__main__':
    main()