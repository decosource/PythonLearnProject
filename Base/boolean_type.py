#операции сравнения все те же и в других языках
a = True
print(5 == 5, 5 != 5,  5 <= 5, 5 >= 5)

x = 45
is_even = x % 2 == 0#проверка на четность и нечетность
is_odd = x % 2 != 0
print(f"is even: {is_even}, is odd: {is_odd}")

list_var = [-32, 98]
is_in_range = (x >= list_var[0]) and x <= list_var[1]
#оператор 'и'
is_out_range = x < list_var[0] or x > list_var[1]
#оператор 'или'
print(f"is in range: {is_in_range}; is out range: {is_out_range}")

is_true = not True
print(is_true)
#оператор 'не', аналог !

#самый высокий приоритет у not -> and -> or
print(bool(), bool(0),bool(4567), bool("a"), bool(''))
#каст к типу bool

a, b, x = map(float, input().split())
res_in = x >= a and x < b
res_not_in = x <= a or x >= b
print(res_in,res_not_in)