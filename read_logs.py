from datetime import datetime

# Список все уровней логирования
levels = {'INFO', 'WARNING', 'ERROR', 'CRITICAL', 'DEBUG', 'NOTSET'}
# Список HTTP методов
methods = {'GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS'}


def parse_line(line: str)-> dict | None:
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
        status = int(status)
    except ValueError:
        return None

    if not (100 <= status <= 599):
        return None

    # Отсеиваем если время запроса не числовое
    try:
        durations_ms = int(durations_ms)
    except ValueError:
        return None

    if durations_ms < 0:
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
            record = parse_line(line)
            if record is not None:
                records.append(record)
    return records


