from datetime import *


def parse_lines(line: str)-> dict | None:
    """Функция  парсинга строк и проверка на валидность"""
    line = line.strip()
    part = line.split()
    # print(part)
    # Отсеивание строк менее с чем 7 параметрами или более
    if len(part) != 7:
        # bad_lst_lines.append(line)
        return None
    date_log, time_log, level, method, endpoint, status, time_end = part
    # Проверка на формат даты и времени,если не подходит под заданный формат даты и времени
    try:
        datetime.strptime(f'{date_log} {time_log}', "%Y-%m-%d %H:%M:%S")
    except ValueError:
        # bad_lst_lines.append(line)
        return None

    levels_lst = ['INFO', 'WARNING', 'ERROR', 'CRITICAL']
    methods_lst = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']
    # Убераем невалидные уровни логгирования
    if level not in levels_lst:
        # bad_lst_lines.append(line)
        return None

    # Убераем невалидные методы если не является методом из списка
    if method not in methods_lst:
        # bad_lst_lines.append(line)
        return None

    # Убераем невалидные эндпоинты
    if not endpoint.startswith('/'):
        # bad_lst_lines.append(line)
        return None

    # Убираем невалидные статус код если это не число и не начинается с 1 2 3 4 5
    try:
        int(status)
    except ValueError:
        # bad_lst_lines.append(line)
        return None

    if not status.strip().startswith(('1', '2', '3', '4', '5')):
        # bad_lst_lines.append(line)
        return None

    # убираем невалидное время выполнения запроса если не число
    try:
        int(time_end)
    except ValueError:
        # bad_lst_lines.append(line)
        return None

    dct_line = dict()
    dct_line['date'] = date_log
    dct_line['time'] = time_log
    dct_line['level'] = level
    dct_line['method'] = method
    dct_line['endpoint'] = endpoint
    dct_line['status_code'] = int(status)
    dct_line['duration_ms'] = int(time_end)
    # Добавление в список словаря сформированного из строк лога


    return dct_line

def parse_logs(file_name: str)->list[dict]:
    """Функция для парсинга целого лога построчно"""
    with open(file_name) as f:
        records = []

        # bad_lst_lines = []
        for line in f:
            record = parse_lines(line)
            if record is not None:
                records.append(record)
    return records






if __name__ == '__main__':
    print(parse_logs("logs/access_invalid.log"))

