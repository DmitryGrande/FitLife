# Проект FitLife - MVP версия 1.0


# 1. Знакомство
print("Привет, меня зовут FitLife - MVP версия 1.0")
user_name = input("Как Вас зовут: ")
user_age = int(input("Какой у Вас возраст: "))


# 2. Сбор данных
user_weight = float(input("Введите Ваш вес, например : 60 : "))
user_height = float(input("Введите Ваш рост, например : 1.75 :"))


# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
bmi = round(user_weight / (user_height ** 2), 1)


# Подсчет воды: вес * 30 мл
water_needed = user_weight * 30
water_l = water_needed / 1000


# 4. Вывод красивого результата
print(f"Привет, {user_name}!")
print(f"Ваш возраст: {user_age}")
print(f"Ваш индекс массы тела составляет: {bmi}")
print(f"Рекомендуемая норма воды(в литрах): {water_l}")

print("Расчет окончен. Будьте здоровы!")
