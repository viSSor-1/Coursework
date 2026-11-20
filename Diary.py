import json
import datetime

def main():
    diary_menu()
    x = int(input('Введите цифру от 1 до 4: '))
    #try: (защита от случайно введенной буквы)
    if x==1:
        add_note()
    elif x==2:
        all_notes()
    elif x==3:
        search_notes()
    # elif x==4:
    #     delete_note()
        # else:
        #     print('Вы вышли. Возвращайтесь снова с новыми записями!')
        #     break
            
    
    


def diary_menu():
    print('=Добро пожаловать в Ваш дневник!=')
    print('-' * 30)
    print('1. Добавить запись')
    print('2. Просмотреть все записи')
    print('3. Поиск записи по ключевым словам')
    print('4. Удалить запись')
    print('5. Выйти из дневника')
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
        return

def search_notes():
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
            
        
    
      
main()