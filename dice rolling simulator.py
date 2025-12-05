import random

def roll_dice():
    dice_rolling={1: (
        "┌─────┐",
        "│     │",
        "│  ●  │",
        "│     │",
        "└─────┘"
    ), 2: (
        "┌─────┐",
        "│ ●   │",
        "│     │",
        "│   ● │",
        "└─────┘"
    ), 3: (
        "┌─────┐",
        "│ ●   │",
        "│  ●  │",
        "│   ● │",
        "└─────┘"
    ),  4: (
        "┌─────┐",
        "│ ● ● │",
        "│     │",
        "│ ● ● │",
        "└─────┘"
    ),5: (
        "┌─────┐",
        "│ ● ● │",
        "│  ●  │",
        "│ ● ● │",
        "└─────┘"
    ), 6: (
        "┌─────┐",
        "│ ● ● │",
        "│ ● ● │",
        "│ ● ● │",
        "└─────┘"
    )}
    roll=input('roll dice yes or no?: ')

    while roll=='yes':
        dice1=random.randint(1,6)
        dice2=random.randint(1,6)

        print('dice rolled: {} and {}'.format(dice1,dice2))
        print('\n'.join(dice_rolling[dice1]))
        print('\n'.join(dice_rolling[dice2]))

        roll=input('roll again? yes or no: ')


roll_dice()
