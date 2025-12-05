print('welcome to your to your to do list'.title())

class List:
    def __init__(self):
        self.Task=[]
        number_of_task = int(input('How many task do you want to add? '.title()))
        for y in range(number_of_task):
            y = input('enter a task ')
            self.Task.append(y)
        print('Your tasks: ')
        for index,task in enumerate(self.Task,start=1):
            print(f'{index}: {task}')

    def add(self):
        number_of_added_task=int(input('how many task do you want to add  '))
        for y in range(number_of_added_task):
            y=input('enter the tasks ')
            self.Task.append(y)

    def remove(self):
        task_to_remove=input('What do you want to remove? ')
        while task_to_remove not in self.Task:
            task_to_remove=input('not in your list choose a correct task to remove ')
        else:
            self.Task.remove(task_to_remove)

    def edit(self):
        task_to_change=int(input('Enter the position of the task you want to edit '))
        self.Task[task_to_change-1]=input('Enter the new task ')

    def menu(self):
        while True:
            print('what do you want to do?')
            print('\n 1: Add\n 2: Remove\n 3: Edit \n 4: Quit')
            choice=input()
            while choice not in ['add','remove','edit','quit']:
                choice=input('choose between add,remove,edit,and quit ')
            if choice=='add':
                self.add()
                for index, task in enumerate(self.Task, start=1):
                    print(f'{index}: {task}')
            elif choice=='remove':
                self.remove()
                for index, task in enumerate(self.Task, start=1):
                    print(f'{index}: {task} ')
            elif choice=='edit':
                self.edit()
                for index,task in enumerate(self.Task,start=1):
                    print(f'{index}: {task}')
            elif choice=='quit':
                print('you quit')
                break


function=List()
function.menu()