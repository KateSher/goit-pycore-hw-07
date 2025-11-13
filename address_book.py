from collections import UserDict
from datetime import datetime, date, timedelta

class Field:
    """
    Базове поле запису (зберігає значення та текстове подання).
    """
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Ім'я контакту (обов'язкове поле)."""
    pass


class Phone(Field):
    """
    Номер телефону з валідацією (рівно 10 цифр).
    """
    def __init__(self, value):
        # перевірка формату: тільки цифри і довжина 10
        if not isinstance(value, str) or not value.isdigit() or len(value) != 10:
            raise ValueError("Phone must be 10 digits.")
        super().__init__(value)


class Birthday(Field):
    """
    Дата народження у форматі DD.MM.YYYY (перевірка + зберігаємо date).
    """
    def __init__(self, value: str):
        try:
            dt = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
        super().__init__(dt)

    def __str__(self):
        return self.value.strftime("%d.%m.%Y")


class Record:
    """
    Запис контакту: зберігає ім'я, список телефонів і (необов’язково) birthday.
    """
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []
        self.birthday = None  # або Birthday

    def add_phone(self, phone: str):
        """
        Додає номер телефону (рядок з 10 цифр).
        """
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str):
        """
        Видаляє перший збіг номера телефону.
        Якщо номер не знайдено — кидає виняток ValueError.
        """
        for i, p in enumerate(self.phones):
            if p.value == phone:
                self.phones.pop(i)
                return
        raise ValueError("Phone not found.")

    def edit_phone(self, old_phone: str, new_phone: str):
        """
        Замінює old_phone на new_phone.
        Якщо old_phone не знайдено — кидає виняток ValueError.
        """
        for i, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[i] = Phone(new_phone)
                return
        raise ValueError("Phone not found.")

    def find_phone(self, phone: str):
        """
        Повертає номер (рядок), якщо знайдений у записі, інакше None.
        """
        for p in self.phones:
            if p.value == phone:
                return p.value
        return None

    def add_birthday(self, birthday_str: str):
        """
        Додає/оновлює день народження (DD.MM.YYYY).
        """
        self.birthday = Birthday(birthday_str)

    def __str__(self):
        phones_part = "; ".join(p.value for p in self.phones) if self.phones else "-"
        bday_part = str(self.birthday) if self.birthday else "-"
        return f"Contact name: {self.name.value}, phones: {phones_part}, birthday: {bday_part}"


class AddressBook(UserDict):
    """
    Адресна книга: зберігає записи у self.data за ключем name.
    """
    def add_record(self, record: Record):
        """
        Додає Record до книги (ключ — ім'я контакту).
        """
        self.data[record.name.value] = record

    def find(self, name: str):
        """
        Повертає Record за ім'ям або None.
        """
        return self.data.get(name)

    def delete(self, name: str):
        """
        Видаляє запис за ім'ям (якщо існує).
        """
        if name in self.data:
            del self.data[name]

    def get_upcoming_birthdays(self):
        """
        Повертає відсортований список пар:
        [(дата_привітання: date, [(ім'я: str, дата_народження_str: 'DD.MM.YYYY'), ...]), ...]
        Інтервал: [сьогодні; сьогодні + 7 днів] включно.
        Якщо ДН припадає на суботу/неділю — переносимо привітання на понеділок.
        """
        today = date.today()
        end = today + timedelta(days=7)

        buckets = {}  # {date: [(name, birth_date_str), ...]}

        for rec in self.data.values():
            if not rec.birthday:
                continue

            birth_date = rec.birthday.value          # datetime.date (реальна дата народження)
            bd_this_year = birth_date.replace(year=today.year)

            # якщо в цьому році вже минуло — беремо наступний рік
            if bd_this_year < today:
                bd_this_year = bd_this_year.replace(year=today.year + 1)

            # лише якщо у вікні [сьогодні; сьогодні+7]
            if not (today <= bd_this_year <= end):
                continue

            # переносимо привітання з вихідних на понеділок
            congratulate_date = bd_this_year
            if congratulate_date.weekday() == 5:      # субота
                congratulate_date = congratulate_date + timedelta(days=2)
            elif congratulate_date.weekday() == 6:    # неділя
                congratulate_date = congratulate_date + timedelta(days=1)

            buckets.setdefault(congratulate_date, []).append(
                (rec.name.value, birth_date.strftime("%d.%m.%Y"))
            )

        # повертаємо відсортованим за датою списком
        return sorted(buckets.items(), key=lambda x: x[0])
