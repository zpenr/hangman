import random
class Word():
    def __init__(self, words):
        self.word = words[random.randint(0,len(words)-1)]
        self.lenght = len(self.word)
        self.guessLeters = ['_' for i in range(self.lenght)]
    
    def checkLetter(self, letter):
        letterIndex = self.word.find(letter)
        if letterIndex !=-1:
            while letterIndex != -1:
                self.guessLeters[letterIndex] = f'{letter}'
                start = letterIndex+1
                letterIndex = self.word.find(letter,start)
            return 1
        else: return 0
    def checkEmptyLetters(self):
        return '_' not in self.guessLeters

    def draw(self):
        return ''.join(self.guessLeters)