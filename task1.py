def count_digit(number, digit):
    if number<10:
        if number==digit:
           return 1
        else:
           return 0  
    n = number % 10
    d = number // 10
    rt = count_digit(d, digit)
    if n == digit:
        return rt + 1
    else:
        return rt
print(count_digit(707170, 7))
print(count_digit(12121, 1))
print(count_digit(0, 0))
print(count_digit(1234, 9))