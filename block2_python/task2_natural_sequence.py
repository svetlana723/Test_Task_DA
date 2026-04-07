# Задание 2: Натуральная последовательность
# Реализовать функцию (или тело функции), которая находит единственное отсутствующее число из последовательности натуральных чисел 1,2,…,n.
# # Пример:
# nums = [1, 2, 3, 4, 5, 6, 8, 9, 10, 11]
# print(missing_number(nums))
# # Вывод: 
# 7
from typing import List

def missing_number(nums: List[int]) -> int:
    for i in range(len(nums)):
        if i + 1 != nums[i]:
            return i + 1
    else:
        return i + 2

def main():
    nums = [1, 2, 3, 4, 5, 6, 8, 9, 10, 11]
    print(f"return {missing_number(nums)}, expected {7}")

    nums = [2, 3, 4, 5, 6]
    print(f"return {missing_number(nums)}, expected {1}")

    nums = [1, 2, 3, 4]
    print(f"return {missing_number(nums)}, expected {5}")

    nums = [1]
    print(f"return {missing_number(nums)}, expected {2}")

    nums = [2]
    print(f"return {missing_number(nums)}, expected {1}")

if __name__ == '__main__':
    main()
