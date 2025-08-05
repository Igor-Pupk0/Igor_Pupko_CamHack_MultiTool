def clean_string(input_string):
    """
    Оставляет только ASCII символы + ВСЕ пробельные символы (отступы, табы, переносы строк)
    
    :param input_string: Строка с любыми символами (Unicode, бинарные данные и т.д.)
    :return: Очищенная строка с ASCII + пробелы/переносы
    """
    return ''.join(
        char for char in input_string 
        if (32 <= ord(char) <= 126) or (char.isspace())
    )