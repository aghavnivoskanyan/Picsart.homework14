#1
try:
    x = float(input('mutqagreq arajin tivy'))
    y = float(input('mutqagreq erkrord tivy'))
    print(x/y)
except ValueError:
    print('mutqagrvacy tiv che')
except ZeroDivisionError:
    print('zroyi vra chi kareli bajanel')

#2
try:
    x=float(input('mutqagreq tiv'))
    print(x)
except ValueError:
    print('mutqagrvacy tiv che')
#3
def validate_age(age):
    if age<0:
        raise ValueError('tariqy bacasakan e')
    return age
print(validate_age(8))

#4
def get_element(items, index):
    try:
        print(items[index])
    except IndexError:
        print('indexy sxal e')
get_element([4,5,7],8)

#5
dct={'a':1, 'b':2}
key=input('your key')
try:
    print(dct[key])
except KeyError:
    print('key is wrong')

#6
x=input('mutqagreq tiv')
try:
    x=int(x)
except ValueError:
    print('mutqagrvacy tiv che')
else:
    print(x)
finally:
    print('Program finished')

#7
def check_number(number):
    if number<0:
        raise ValueError('tivy bacasakan e')
check_number(7)

#8
def withdraw(balance, amount):
    if amount<0 or amount>balance:
        raise ValueError('գումարը բացասական է կամ գերազանցում է balance-ը։')
withdraw(5,3)

#9
try:
    x=float(input('mutqagreq tivy'))
    x=x**2
except ValueError:
    print('mutqagrvacy tiv che')
else:
    print(x)
finally:
    print('Program finished')

#10
from collections.abc import Iterable
def my_map(func, *iterables):
    if not callable(func):
        raise TypeError('function is not callable')
    iterators=[]
    for i in iterables:
        if not isinstance(i, Iterable):
            raise TypeError('object is not iterable')
        iterators.append(iter(i))
    while True:
        args=[]
            for it in iterators:
                args.append(next(it))











