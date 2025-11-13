from decorators import input_error
from address_book import AddressBook, Record

@input_error
def add_contact(args, book: AddressBook):
    """
    add [name] [phone] -> створити контакт або додати телефон до існуючого.
    """
    if len(args) < 2:
        raise ValueError("Give me name and phone please.")
    name, phone = args[0], args[1]
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    """
    change [name] [old_phone] [new_phone] -> замінити телефон.
    """
    if len(args) < 3:
        raise ValueError("Give me name and phone please.")
    name, old_phone, new_phone = args[0], args[1], args[2]
    record = book.find(name)
    if record is None:
        raise KeyError("Contact not found.")
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_phone(args, book: AddressBook):
    """
    phone [name] -> показати телефони контакту.
    """
    if len(args) != 1:
        raise ValueError("Enter user name")
    name = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError("Contact not found.")
    if not record.phones:
        return "No phones saved."
    return "; ".join(p.value for p in record.phones)


@input_error
def show_all(args, book: AddressBook):
    """
    all -> усі контакти рядками 'Contact name: ..., phones: ..., birthday: ...'
    """
    if not book.data:
        return "No contacts saved."
    return "\n".join(str(rec) for rec in book.data.values())


@input_error
def add_birthday(args, book: AddressBook):
    """
    add-birthday [name] [DD.MM.YYYY] -> додати/оновити день народження.
    """
    if len(args) < 2:
        raise ValueError("Enter user name and birthday in format DD.MM.YYYY")
    name, bday = args[0], args[1]
    record = book.find(name)
    if record is None:
        # якщо контакту немає — створимо і додамо ДН
        record = Record(name)
        book.add_record(record)
    record.add_birthday(bday)  # валідація формату в класі Birthday
    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):
    """
    show-birthday [name] -> показати день народження контакту.
    """
    if len(args) != 1:
        raise ValueError("Enter user name")
    name = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError("Contact not found.")
    if not record.birthday:
        return "Birthday not set."
    return str(record.birthday)


@input_error
def birthdays(args, book: AddressBook):
    """
    birthdays -> список привітань на 7 днів вперед у форматі:
    DD.MM.YYYY congratulate: Name1 (DD.MM.YYYY), Name2 (DD.MM.YYYY)
    """
    schedule = book.get_upcoming_birthdays()
    if not schedule:
        return "No birthdays in the next 7 days."

    lines = []
    for day, people in schedule:
        people_str = ", ".join(f"{name} ({bd_str})" for name, bd_str in people)
        lines.append(f"{day.strftime('%d.%m.%Y')} congratulate: {people_str}")
    return "\n".join(lines)


def help_message():
    return (
        "Commands:\n"
        "  hello\n"
        "  add <name> <phone>\n"
        "  change <name> <old_phone> <new_phone>\n"
        "  phone <name>\n"
        "  all\n"
        "  add-birthday <name> <DD.MM.YYYY>\n"
        "  show-birthday <name>\n"
        "  birthdays\n"
        "  close | exit\n"
    )
