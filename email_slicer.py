def main():
    print('welcome to the email slicer ')
    print('')

    email_input=input('enter your email address: ')
    (username, domain)=email_input.split('@')
    (domain, extension)=domain.split('.')
    return f'your username is {username}, the domain is {domain} and the extension is {extension} '

while True:
    x=main()
    print(x)

    y=input('do you want tu quit? ')
    if y!='no':
        break