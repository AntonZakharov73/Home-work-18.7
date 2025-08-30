import random

# список учеников
students = ['Аполлон', 'Ярослав', 'Александра', 'Дарья', 'Ангелина']
# отсортируем список учеников
students.sort()
# список предметов
classes = ['Математика', 'Русский язык', 'Информатика']
# пустой словарь с оценками по каждому ученику и предмету
students_marks = {}
# сгенерируем данные по оценкам:
# цикл по ученикам
for student in students:  # 1 итерация: student = 'Александра'
    students_marks[student] = {}  # 1 итерация: students_marks['Александра'] = {}
    # цикл по предметам
    for class_ in classes:  # 1 итерация: class_ = 'Математика'
        marks = [random.randint(1, 5) for i in range(3)]  # генерируем список из 3х случайных оценок
        students_marks[student][class_] = marks  # students_marks['Александра']['Математика'] = [5, 5, 5]
# выводим получившийся словарь с оценками:
for student in students:
    print(f'''{student}
            {students_marks[student]}''')

print('''
        Список команд:
        1. Добавить оценки ученика по предмету
        2. Удалить оценку ученика по предмету
        3. Редактировать оценку ученика по предмету
        4. Вывести средний балл по всем предметам по каждому ученику
        5. Вывести все оценки по всем ученикам
        6. Вывести все оценки для определенного ученика
        7. Вывести средний балл по каждому предмету для определенного ученика
        8. Выход из программы
        ''')

while True:
    command = int(input('Введите команду: '))
    if command == 1:
        print('1. Добавить оценку ученика по предмету')
        # считываем имя ученика
        student = input('Введите имя ученика: ')
        # считываем название предмета
        class_ = input('Введите предмет: ')
        # считываем оценку
        mark = int(input('Введите оценку: '))
        # если данные введены верно
        if student in students_marks.keys() and class_ in students_marks[student].keys():
            # добавляем новую оценку для ученика по предмету
            students_marks[student][class_].append(mark)
            print(f'Для {student} по предмету {class_} добавлена оценка {mark}')
        # неверно введены название предмета или имя ученика
        else:
            print('ОШИБКА: неверное имя ученика или название предмета')
    elif command == 2:
        print('2. Удалить оценку ученика по предмету')
        student = input('Введите имя ученика: ')
        class_ = input('Введите предмет: ')
        mark = int(input('Введите оценку для удаления: '))
        if student in students_marks.keys() and class_ in students_marks[student].keys():
            if mark in students_marks[student][class_]:
                students_marks[student][class_].remove(mark)
                print(f'Оценка {mark} удалена для {student} по предмету {class_}')
            else:
                print('ОШИБКА: оценка не найдена')
        else:
            print('ОШИБКА: неверное имя ученика или название предмета')
    elif command == 3:
        print('3. Редактировать оценку ученика по предмету')
        student = input('Введите имя ученика: ')
        class_ = input('Введите предмет: ')
        old_mark = int(input('Введите старую оценку: '))
        new_mark = int(input('Введите новую оценку: '))
        if student in students_marks.keys() and class_ in students_marks[student].keys():
            if old_mark in students_marks[student][class_]:
                index = students_marks[student][class_].index(old_mark)
                students_marks[student][class_][index] = new_mark
                print(f'Оценка {old_mark} изменена на {new_mark} по предмету {class_}')
            else:
                print('ОШИБКА: старая оценка не найдена')
        else:
            print('ОШИБКА: неверное имя ученика или название предмета')
    elif command == 4:
        print('4. Вывести средний балл по всем предметам по каждому ученику')
        # цикл по ученикам
        for student in students:
            print(student)
            # цикл по предметам
            for class_ in classes:
                # находим сумму оценок по предмету
                marks_sum = sum(students_marks[student][class_])
                # находим количество оценок по предмету
                marks_count = len(students_marks[student][class_])
                # выводим средний балл по предмету
                print(f'{class_} - {marks_sum // marks_count}')
            print()
    elif command == 5:
        print('5. Вывести все оценки по всем ученикам')
        # выводим словарь с оценками:
        # цикл по ученикам
        for student in students:
            print(student)
            # цикл по предметам
            for class_ in classes:
                print(f'\t{class_} - {students_marks[student][class_]}')
            print()
    elif command == 6:
        print('6. Вывести все оценки для определенного ученика')
        student = input('Введите имя ученика: ')
        if student in students_marks.keys():
            print(f'Оценки для {student}:')
            for class_ in classes:
                print(f'\t{class_} - {students_marks[student][class_]}')
            print()
        else:
            print('ОШИБКА: неверное имя ученика')
    elif command == 7:
        print('7. Вывести средний балл по каждому предмету для определенного ученика')
        student = input('Введите имя ученика')
        if student in students_marks.keys():
            print(f'Средний балл для {student}:')
            for class_ in classes:
                marks_sum = sum(students_marks[student][class_])
                marks_count = len(students_marks[student][class_])
                print(f'\t{class_} - {marks_sum // marks_count}')
            print()
        else:
            print('ОШИБКА: неверное имя ученика')
    elif command == 8:
        print('8. Выход из программы')
        break