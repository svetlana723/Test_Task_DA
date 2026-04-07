def task1_result():
    return round(6 * (1 - 5**6/6**6), 2)

def task2_result(n):
    return round(((n + 1) * (2 * n + 1))/(6 * n),1)

def task3_result(t):
    from math import log, e
    l = - log(0.05)/30
    result = 1 - e**(- l * t)
    print(l)
    return round(result * 100, 1)

def main():
    print(task1_result())
    print(task2_result(79))
    print(task3_result(10))
    print(task3_result(27))

if __name__ == '__main__':
    main()
