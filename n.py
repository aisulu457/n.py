students = []
grades = {}
def add_student():
    name = input('Введите имя: ')
    if name in students:
        print('Студент уже есть.')
    else:
        grade = int(input('Введите оценку (1-5):'))
        if grade >= 1 and grade<=5:
            students.append(name)
            grades[name]=grade
            print('Студент добавлен')
        else:
            print('Оценка должна быть от 1 до 5.')
    
def show_student():
    if len(students) == 0:
        print('Список пуст.')
    else:
        for name in students:
            print(name, '-', grades[name])

def find_student():
    name = input('Введите имя для поиска: ')
    if name in students:
        print('Оценка', grades[name])
    else:
        print('Студент не найден')

def delete_student():
    name = input('Введите имя для удаления: ')
    if name in students:
        students.remove(name)
        del grades[name]
        print('Удален')
    else:
        print('Студент не найден')

def change_grade():
    name = input('Введите имя:')

    if name in students:
        grade =int(input('Введите новую оценку (1-5):'))

        if grade >=1 and grade<=5:
            grades[name] = grade
            print('Оценка изменена.')
        else:
            print('Неверная оценка.')
    else:
        print('Студент не найден.')
           
while True:
    print('1-Добавить студента')
    print('2-Показать всех')
    print('3-Найти студента')
    print('4-Удалить студента')
    print('5-Изменить оценку')
    print('0-Выход')

    choice = input('Выберите функцию: ')

    if choice == '1':
        add_student()
    elif choice == '2':
        show_student()
    elif choice == '3':
        find_student()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        change_grade()
    elif choice == '0':
        print('Программа завершена')
        break
    else:
        print('Неверный выбор')