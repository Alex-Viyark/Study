'''
IP-адрес состоит из четырех чисел из диапазона от 0 до 255 (включительно), разделенных точкой.

Напишите функцию generate_ip_address(), которая с помощью модуля random генерирует и возвращает случайный корректный IP-адрес.
'''
#code
from random import*
def generate_ip_address():
    return '.'.join(str(randint(0,255)) for _ in range(4))



