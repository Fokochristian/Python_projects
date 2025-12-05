import random

print('\nwelcome to  my rock,paper,scissors game\n'.title())

class Players:
    def __init__(self):
        options=['rock','paper','scissors']
        self.player_choice=input('choose between rock,paper, scissors ')
        while self.player_choice not in options:
            self.player_choice=input('choose the correct thing BITCH ')
        self.computer_choice=random.choice(options)

    def check_winner(self):
        print(f'you choose {self.player_choice} and the computer choose {self.computer_choice} ')
        if self.player_choice==self.computer_choice:
            return "It's a Tie!"
        elif self.player_choice=='rock':
            if self.computer_choice=='scissors':
                return 'Rock smashes Scissors! You win!'
            else:
                return 'Paper covers Rock! You lose Bitch!'
        elif self.player_choice == 'paper':
            if self.computer_choice == 'rock':
                return 'Paper covers Rock! You win!'
            else:
                return 'Scissors cuts Paper! You lose Bitch!'
        elif self.player_choice == 'scissors':
            if self.computer_choice == 'paper':
                return 'Scissors cuts Paper! You win '
            else:
                return 'Rock smashes Scissors! You lose BITCH!'
        return None


while True:
    player=Players()
    print(player.check_winner())

    replay=input('Do you still want to play yes or no? ')

    if replay!='yes':
        print('Thanks for Playing BITCH')
        break

