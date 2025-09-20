t = (1, 2, 3)
try:

    t[1] = 100
    print(t)
except:
    print('В кортеже нельзя присваивать элементы, потому что это неизменяемый тип данных')

t1 = (4,5)
t2 = t + t1
print(t2)
print(t2.count(3))
print(t2.index(4))
print(t)



