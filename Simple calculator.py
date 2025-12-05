
print('welcome to my simple calculator to add,substract,multiply,and divide two numbers')



def add():
    a=int(input('enter the 1st number'))
    b=int(input('enter the 2nd number'))
    return a+b

def substract():
    a=int(input('enter the 1st number'))
    b=int(input('enter the 2nd number'))
    return a-b

def multiply():
    a=int(input('enter the 1st number'))
    b=int(input('enter the 2nd number'))
    return a*b

def divide():
    a=int(input('enter the 1st number'))
    b=int(input('enter the 2nd number'))
    return a/b

while True:
    y=input('choose the operation you want to perform ')
    while y not in ['add','substract','multiply','divide']:
        y=input('choose correctly BITCH ')
    else:
        if y=='add':
            x=add()
            print(x)
        elif y=='substract':
            x=substract()
            print(x)
        elif y=='multiply':
            x=multiply()
            print(x)
        elif y=='divide':
            x=divide()
            print(x)

    replay=input('do you want to perform another operation? ')

    if replay!='yes':
        print('Fine then')
        break