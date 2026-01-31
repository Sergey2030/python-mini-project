length_text = 0

original_text = input("Введите сообщение")
print(original_text)

length_text = len(original_text)
print(length_text)

print("Второй символ: ", original_text[1])
print("Последний символ: ", original_text[-1])

print("Первые 3 символа: ", original_text[:3])
print("Последние 3 символа: ", original_text[3:])

print("\u001b[31m")
print("Цвет изменился")
print("\u001b[0m")

print("Вернули обратно")

text = 'Привет, мир! Давай закрасим чать этого текста'
print(text)

color_start = int(input("Выберите индекс от куда начнем закрашивать"))
color_end = int(input("Выберите индекс где закончим закрашивать"))

color_name = input("Выберите цвет \n 1. Красный \n 2. Синий \n 3. Зеленый")

if color_name == "1":
    color_code = "\033[31m"  
elif color_name == "2":
    color_code = "\033[34m"  
elif color_name == "3":
    color_code = "\033[32m"  
else:
    color_code = "\033[0m" 

print(text[:color_start] + color_code + text[color_start:color_end] + "\033[0m" + text[color_end])


print(original_text, "\n Замените в этом слове символ")
old_char = input("Какой символ заменим?")
new_char = input("На какой символ?")

original_text = original_text.replace(old_char, new_char)

print("Получилось:", original_text)

modified_text = "Здравствуйте!"

even_chars = modified_text[0::2]
odd_chars = modified_text[1::2]

print("Срез по четным символам:", even_chars)
print("Срез по нечетным символам:", odd_chars)

print("Вот наш обычный текст: ", original_text)
print("А вто перевернутый ", original_text[::-1])


middle_index = len(original_text) // 2

swapped_text = f"{original_text[middle_index:]}{original_text[:middle_index]}"

print("Текст с поменянными частями:", swapped_text)
