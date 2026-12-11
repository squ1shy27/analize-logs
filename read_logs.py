from datetime import datetime

# Список все уровней логирования
levels = {'INFO', 'WARNING', 'ERROR', 'CRITICAL', 'DEBUG', 'OPTIONAL'}
# Список HTTP методов
methods = {'GET', 'POST', 'PUT', 'DELETE', 'PATCH'}
# Список всех возможных статус кодов
http_status_codes = {
    100, 101, 102, 103,
    200, 201, 202, 203, 204, 205, 206, 207, 208, 226,
    300, 301, 302, 303, 304, 305, 307, 308,
    400, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410,
    411, 412, 413, 414, 415, 416, 417, 418, 421, 422, 423,
    424, 425, 426, 428, 429, 431, 451,
    500, 501, 502, 503, 504, 505, 506, 507, 508, 510, 511,
}

def parse_lines(line: str)-> dict | None:
    """Функция  парсинга строк и проверка на валидность"""

    part = line.split()
    # Отсеивание строк менее с чем 7 параметрами или более
    if len(part) != 7:
        return None

    # Распаковка частей списка по переменным
    date_log, time_log, level, method, endpoint, status, durations_ms = part

    # Проверка на формат даты и времени,если не подходит под заданный формат даты и времени
    try:
        datetime.strptime(f'{date_log} {time_log}', "%Y-%m-%d %H:%M:%S")
    except ValueError:

        return None

    # Убераем невалидные уровни логгирования
    if level not in levels:

        return None

    # Убераем невалидные методы если не является методом из списка
    if method not in methods:

        return None

    # Убераем невалидные эндпоинты
    if not endpoint.startswith('/'):

        return None

    # Убираем невалидные статус код если это не чисом
    try:

        status = int(status.strip())
    except ValueError:

        return None

    if status not in http_status_codes:
        return None

    # Отсеиваем если время запроса не числовое
    try:
        durations_ms = int(durations_ms)

        if durations_ms < 0:
            raise ValueError

    except ValueError:
        return None



    record = {
        'date': date_log,
              'time': time_log,
              'level': level,
              'method': method,
              'endpoint': endpoint,
              'status_code': status,
              'duration_ms': durations_ms
              }


    return record


def parse_logs(file_name: str)->list[dict]:
    """Функция для парсинга целого лога построчно"""
    with open(file_name) as f:
        records = []

        for line in f:
            record = parse_lines(line)
            if record is not None:
                records.append(record)
    return records


