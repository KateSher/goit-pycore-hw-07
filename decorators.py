from functools import wraps

def input_error(func):
    """
    Перехоплює KeyError/ValueError/IndexError у хендлерах
    і повертає текст повідомлення замість падіння програми.
    """
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            # успішний виклик: повертаємо результат обробника
            return func(*args, **kwargs)
        except KeyError as e:
            # відсутній контакт
            return str(e) if str(e) else "Contact not found."
        except ValueError as e:
            # некоректна кількість/формат аргументів / валідація
            return str(e) if str(e) else "Enter the argument for the command"
        except IndexError:
            # звернення до відсутнього елемента
            return "Enter the argument for the command"
    return inner
