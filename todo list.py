#IMPORT
import os; os.system('cls')

#HEADER
print(f'.: TO DO LIST :.\n{"-"*20}\nLIST: Show current list\nADD: Add an item to the list\nRM: Remove item from  the list\n{"-"*20}')

#LIST
todos =[]

#LIST COMMAND
while True:
    command = input('> ').lower()
    if command == 'list':
        if len(todos) == 0:
            print('List is emptry!')
        else:
            for todo in todos:
                print('- ',todo)

#ADD COMMAND
    elif command == 'add':
        todo = input('Add an item:\n> ')
        if todo not in todos:
            todos.append(todo)
            print('You added ['+todo+'] to the list!')
        else:
            print('['+ todo +'] is already i the list!')

#REMOVE COMMAND
    elif command == 'rm':
        if len(todos) == 0:
            print('List is empty!')
        else:
            print('Current list!')
            for todo in todos:
                print('- ', todo)
            todo = input('Pick item to remove!\n> ')
            if todo in todos:
                todos.remove(todo)
                print('You Removed '+ todo +' from the list!')
            else:
                print('['+todo+'] not in list!')

#UNOWN COMMAND
    else:
        print('ERROR: Unknow command!')
