# Задание 3: Факторизация
# Реализовать функцию (или тело функции), которая при введении натурального числа n разбивает его на простые множители (представить его в виде простых чисел).
# # Пример:
# n = 56
# print(prime_factors(n))
# # Вывод:
# [2, 2, 2, 7]
from typing import List

def prime_factors(n: int) -> List[int]:
    result = []

    if n > 1:
        factor = 2
        while n % factor == 0:
            result.append(factor)
            n //= factor

        factor = 3
        while factor * factor <= n:
            if n % factor == 0:
                result.append(factor)
                n //= factor
            else:
                factor += 2

        if n > 1:
            result.append(n)

    return result

def main():
    n = 56
    print(f"n = {n}, {prime_factors(n)}, expected [2, 2, 2, 7]")

if __name__ == '__main__':
    main()
