print('Welcome to your leap year checker')
user_input=input('Enter the year you want to check: ')
while len(user_input)!=4:
    user_input=input('Enter a valid year: ')

def year_checker(year):
    converter=int(year)
    if converter%4==0:
        print('It is a leap year')
    else:
        print('It is not a leap year')

year_checker(user_input)