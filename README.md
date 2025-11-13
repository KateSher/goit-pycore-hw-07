
# Тема 10. Домашня робота. Розширене об'єктно-орієнтоване програмування в Python

Мета: об’єднати попередні частини в невеликий проєкт із класами та командами бота.

## Структура
```
address_book.py   # Field/Name/Phone/Birthday/Record/AddressBook (+get_upcoming_birthdays)
decorators.py     # @input_error для обробки KeyError/ValueError/IndexError
commands.py       # обробники команд для бота (add/change/phone/all + birthday команди)
parser.py         # parse_input()
main.py           # цикл бота
```
Запуск:
```bash
python main.py
```

## Команди
- `hello` — привітання.
- `add <name> <phone>` — створити контакт або додати телефон (валідація: 10 цифр).
- `change <name> <old_phone> <new_phone>` — оновити телефон.
- `phone <name>` — показати телефони контакту.
- `all` — показати всі контакти з днями народження (якщо задані).
- `add-birthday <name> <DD.MM.YYYY>` — додати/оновити день народження (валідація формату).
- `show-birthday <name>` — показати день народження контакту.
- `birthdays` — вивести графік привітань на 7 днів уперед у форматі:  
  `DD.MM.YYYY congratulate: Name1 (DD.MM.YYYY), Name2 (DD.MM.YYYY)`  
  Якщо День народження на вихідних, привітання переноситься на понеділок.
- `close | exit` — завершити роботу.

## Перевірка (уривок реальної сесії)
```
Welcome to the assistant bot!
Enter a command: hello
How can I help you?
Enter a command: John
Invalid command. Type 'help'.
Enter a command: help
Commands:
  hello
  add <name> <phone>
  change <name> <old_phone> <new_phone>
  phone <name>
  all
  add-birthday <name> <DD.MM.YYYY>
  show-birthday <name>
  birthdays
  close | exit

Enter a command: add John
Give me name and phone please.
Enter a command: add John 123
Phone must be 10 digits.
Enter a command: add John 1234567891
Contact updated.
Enter a command: phone John
1234567891
Enter a command: change John 0507594136
Give me name and phone please.
Enter a command: change John 1234567891 0507594136
Contact updated.
Enter a command: phone John
0507594136
Enter a command: add-birthday John 14.11.1987
Birthday added.
Enter a command: show-birthday John
14.11.1987
Enter a command: add Mary 7869842582
Contact added.
Enter a command: add Nick 5971568454
Contact added.
Enter a command: add Ann 9879585314
Contact added.
Enter a command: add-birthday Ann 15.11.1972
Birthday added.
Enter a command: add-birthday Mary 20.04.2001
Birthday added.
Enter a command: all
Contact name: John, phones: 0507594136, birthday: 14.11.1987
Contact name: Mary, phones: 7869842582, birthday: 20.04.2001
Contact name: Nick, phones: 5971568454, birthday: -
Contact name: Ann, phones: 9879585314, birthday: 15.11.1972
Enter a command: birthdays
14.11.2025 congratulate: John (14.11.1987)
17.11.2025 congratulate: Ann (15.11.1972)
Enter a command: exit
Good bye!
```