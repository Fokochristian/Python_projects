while True:
    x={'foko':'a great guy','bro':'a great guy','free':'a great guy'}
    c=input('enter the word you wanna know: ')
    if c in x:
        print(f'{c} means {x[c]}')
    else:
        print('not in dictionary')

    replay=input('do you want to continue? ')
    if replay!='yes':
        break

