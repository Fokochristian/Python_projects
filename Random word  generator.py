import string
import random

character=list(string.ascii_letters)

def word_generator():
    length=int(input('enter the words length '))

    random.shuffle(character)

    word=[]

    for x in range(length):
        word.append(random.choice(character))

    random.shuffle(word)

    word=''.join(word)

    print(word)

number=int(input('how many words do you want to generate? '))

for x in range(number):
   word_generator()










