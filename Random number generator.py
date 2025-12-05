import random

numbers=[]

for number in range(1000):
    numbers.append(number)

random.shuffle(numbers)

length=int(input('choose how many numbers are to be selected '))

final=[]
for x in range(length):
    final.append(random.choice(numbers))

print(final)
