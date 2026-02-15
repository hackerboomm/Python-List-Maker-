a = 0
list = []
b = 0
print('Input \'over\' For Stop')

while a != 'over':
    b += 1
    c = 'Data ' + str(b) + ': '
    a = input(c)
    if a != 'over':
        list.append(str(a))

if len(list) > 0:
    print(list)
elif len(list) == 0:
    print('(No Datas Inputted)')