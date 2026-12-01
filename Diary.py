import json
import datetime

def main():
    while True:
        print('\n')
        diary_menu()
        try:
            x = int(input('Введите цифру от 1 до 6: '))
            if x==1:
                add_note()
            elif x==2:
                all_notes()
            elif x==3:
                search_by_data()
            elif x==4:
                search_by_words()
            elif x==5:
                delete_note()
            elif x==6:
                print('Вы вышли. Возвращайтесь снова с новыми записями!')
                break
            else: 
                print('Ошибка значения. Введите цифру от 1 до 6.')
            input('\nНажмите Enter, чтобы вернуться в меню...')
        except ValueError:
            print('Ошибка значения. Вы ввели слово!')
            input('\nНажмите Enter, чтобы вернуться в меню...')
                    

            
            
    
    


def diary_menu():
    print('=Добро пожаловать в Ваш дневник!=')
    print('-' * 30)
    print('1. Добавить запись')
    print('2. Просмотреть все записи')
    print('3. Поиск записи по дате')
    print('4. Поиск записи по ключевым словам')
    print('5. Удалить запись')
    print('6. Выйти из дневника')
    print('-' * 30)


def add_note():
    current_time = datetime.datetime.now().strftime('%d.%m.%y')
    title = input('Добавьте заголовок новой записи: ')
    text = input('Добавьте новую запись: ')
    #формируем словарь для присвоения ключа каждому значению
    note = { 
            "time": current_time,
            "title": title,
            "text": text
            }
    #читаем старые записи из файла (если файл есть)
    try: 
        with open('Diary.json', 'r', encoding='utf-8') as file:
            notes = json.load(file) #список старых записей
    except (FileNotFoundError, json.JSONDecodeError):
        notes = [] #при первом запуске файла еще не будет, и программа вылетит, поэтому создаем новый список
    
    notes.append(note) #записываем новую запись в список
    
    with open('Diary.json', 'w', encoding='utf-8') as file: 
        json.dump(notes, file, ensure_ascii=False, indent=4)
        
    print('Запись успешно сохранена')
    

def all_notes():
    try:
        with open('Diary.json', 'r', encoding='utf-8') as file: 
            notes = json.load(file)
            for index, note in enumerate(notes, 1):
                print('\n')
                print(f'--- Запись №{index} ---')
                print(f'Дата: {note['time']}')
                print(f'Заголовок: {note['title']}')
                print(f'Текст: {note['text']}')
    except FileNotFoundError:
        print('Дневник пуст. Создайте новую запись')
        

def search_by_data():
    while True:
        need_time=input('Введите дату для поиска в формате ДД.ММ.ГГ: ') #20.11.26
        try: 
            datetime.datetime.strptime(need_time, '%d.%m.%y')
            break
        except ValueError:
            print('Некорректная дата. Введите в формате ДД.ММ.ГГ (Например, 20.11.26)')
            
    try:
        with open ('Diary.json', 'r', encoding='utf-8') as file:
            notes=json.load(file)
            flag=False
            for index, note in enumerate(notes, 1):
                if need_time == note['time']:
                    print('\n')
                    print(f'--- Запись №{index} ---')
                    print(f'Дата: {note['time']}')
                    print(f'Заголовок: {note['title']}')
                    print(f'Текст: {note['text']}')
                    print('\n')
                    flag=True
            if flag==False:
                print('Записи с такой датой не найдено. Повторите попытку')
    except FileNotFoundError:
        print('Дневник пуст. Добавьте запись')
            

def search_by_words():
    your_word = input('Введите ключевое слово для поиска: ').lower()
    try:
        with open('Diary.json', 'r', encoding='utf-8') as file:
            notes=json.load(file)
            flag=False
            print(f'Результаты поиска по слову {your_word}: ')
            for index, note in enumerate(notes, 1):
                if your_word in note['text'].lower() or your_word in note['title'].lower():
                    print('\n')
                    print(f'--- Запись №{index} ---')
                    print(f'Дата: {note['time']}')
                    print(f'Заголовок: {note['title']}')
                    print(f'Текст: {note['text']}')
                    print(f'\n')
                    flag=True
            if flag==False:
                choice=input(f'Записи со словом {your_word} не найдено. Повторить попытку (1) или выйти (2)? Введите: ')
                if choice=='1':
                    search_by_words()
                if choice=='2':
                    return
    except FileNotFoundError:
        print('Дневник пуст. Добавьте запись.')
    except json.JSONDecodeError:
        print('Ошибка. Файл дневника поврежден.')


def delete_note():
    try:
        with open('Diary.json', 'r', encoding='utf-8') as file:
            notes=json.load(file)
            for index, note in enumerate(notes, 1):
                print('\n')
                print(f'--- Запись №{index} ---')
                print(f'Дата: {note['time']}')
                print(f'Заголовок: {note['title']}')
                print(f'Текст: {note['text']}')
                print(f'\n')
            choice1=input('Введите индекс записи, которую хотите удалить или 0 для отмены действия: ')
            try:
                choice1=int(choice1)
            except ValueError:
                print('Введено не число. Повторите попытку.')
                delete_note()
            if choice1==0:
                print('Удаление отменено')
                return
            index_delete=int(choice1) -1
            if 0 <= index_delete < len(notes):#здесь <= 0, потому что удаленный индекс становится значением меньше на 1, т.е. это защита, если в дневнике 1 запись
                print(f'Вы точно хотите удалить эту запись? ')
                print('\n')
                print(f'--- Запись №{index} ---')
                print(f'Дата: {note['time']}')
                print(f'Заголовок: {note['title']}')
                print(f'Текст: {note['text']}')
                print(f'\n')
                sure=input('Введите да (1) или нет (2): ')
                while True: 
                    try:
                        sure=int(sure)
                        break
                    except ValueError:
                        print('Ошибка значения. Попробуйте снова')
                if sure==1:        
                    deleted=notes.pop(index_delete)
                    with open('Diary.json', 'w', encoding='utf-8') as file:
                        json.dump(notes, file, ensure_ascii=False, indent=4)
                    print(f'Запись №{choice1} успешно удалена!')
                else:
                    choice2=input(f'Удаление записи №{choice1} отменено. Вернуться к удалению (1) или выйти в меню (2)? Введите: ')
                    while True: 
                        try:
                            choice2=int(choice2)
                            break
                        except ValueError:
                            print('Ошибка значения. Попробуйте снова')
                    if choice2==1:
                        delete_note()
                    else:
                        diary_menu()
            else:
                print('Записи с таким индексом не найдено. Повторите попытку. ')
                delete_note()
    except FileNotFoundError:
        print('Дневник пуст. Добавьте запись.')
    except json.JSONDecodeError:
        print('Ошибка. Файл дневника поврежден.') 
main()
                