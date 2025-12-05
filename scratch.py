e=int(input('enter 1st num'))
v=int(input('enter 2nd num'))

def add():
    b=e+v
    return b
def sub():
    b=e-v
    return b

def mul():
    b=e*v
    return b
def div():
    b=e/v
    return b

y=input('choose the operation you wanna perform')

if y=='add':
    x=add()
    print(x)
elif y=='sub':
    x=sub()
    print(x)
elif y=='mul':
    x=mul()
    print(x)
elif y=='div':
    x=div()
    print(x)
