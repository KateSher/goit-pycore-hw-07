def parse_input(user_input):
    """
    Розбиває введений рядок на команду та аргументи.
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.lower(), args
