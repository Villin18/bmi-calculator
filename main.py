def main():
    print("=" * 40)
    print('           КАЛЬКУЛЯТОР ИМТ')
    print("=" * 40)

    try:
        weight = float(input('Введите ваш вес (кг): '))
        height = float(input('Введите ваш рост (м): '))

        if weight <= 0 or height <= 0:
            print("Ошибка: вес и рост должны быть положительными числами!")
            return

        bmi, category = calculate_imt(weight, height)
        display_results(bmi, category)

    except ValueError:
        print("Ошибка: пожалуйста, вводите только числа!")


def calculate_imt(weight, height):
    imt = weight / (height ** 2)

    if imt < 18.5:
        category = "Недостаточный вес"
    elif 18.5 <= imt < 25:
        category = "Нормальный вес"
    elif 25 <= imt < 30:
        category = "Избыточный вес"
    else:
        category = "Ожирение"

    return imt, category


def display_results(bmi, category):
    print("\n" + "-" * 40)
    print(f"ВАШ РЕЗУЛЬТАТ:")
    print(f"ИМТ: {round(bmi, 2)}")
    print(f"Категория: {category}")
    print("-" * 40)


if __name__ == '__main__':
    main()