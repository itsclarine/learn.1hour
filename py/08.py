# List []
# mutable

abc = ['a', 'b', 'c', 'd']

abc.append('e')
abc.remove('a')
for letter in abc:
    print(letter)
    
print('=================')  

# Tuple () 
# imutable
abc = ('a', 'b', 'c')
for letter in abc:
    print(letter)
    
print('=================')      

# Set {}
abc = {'a', 'b', 'c', 'c', 'c'}
letter = input('enter a letter to search: ')

while letter.strip() == '':
    print('sorry! enter with a letter: ')
    letter = input('enter a letter to search: ')

if letter in abc:
    print(f'"{letter}" was found!')
else:
    print(f'sorry! the "{letter}" wasnt found!')
