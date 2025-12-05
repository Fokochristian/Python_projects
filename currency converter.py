def main():
    print('This program will convert currency from US dollars to Pounds Sterling')
    print('')

    dollars=int(input('Enter the amount of dollars you want to convert: '))

    pounds=convert_to_pounds(dollars)

    print('That is',pounds,'Pounds Sterling')


convert_to_pounds=lambda dollars: dollars*0.82
main()
