# Задание 1: Изоморфизмы
# Реализовать функцию (или тело функции), которая проверяет на изоморфность два слова. 
# Пояснение: строки s и t называются изоморфными, если все вхождения каждого символа строки s 
# можно последовательно заменить другим символом и получить строку t. 
# Порядок символов при этом должен сохраняться, а замена — быть уникальной. 
# Так, два разных символа строки s нельзя заменить одним и тем же символом из строки t, 
# а вот одинаковые символы в строке s должны заменяться одним и тем же символом.
# # Пример:
# s = 'paper' 
# t = 'title' 
# print(is_isomorphic(s, t))
# # Вывод: 
# True

def is_isomorphic(s, t):
    if len(s) != len(t):
        return False
    
    mapping_s = {}
    mapping_t = {}
    
    for i in range(len(s)):
        char_s = s[i]
        char_t = t[i]
        
        if char_s not in mapping_s and char_t not in mapping_t:
            mapping_s[char_s] = char_t
            mapping_t[char_t] = char_s
        elif char_s in mapping_s and char_t in mapping_t:
            if mapping_s[char_s] != char_t or mapping_t[char_t] != char_s:
                return False
        else:
            return False
    
    return True

def main():
    s = 'paper'
    t = 'title'
    print(is_isomorphic(s, t))

if __name__ == '__main__':
    main()
