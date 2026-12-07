
from datetime import *

import main


def parsing_logs(file_name: str)->list:
    dct_logs = {}
    with open(file_name) as f:
        lines = f.readlines()
        lst_lines = []
        # bad_lst_lines = []
        for line in lines:
            line = line.strip()
            part = line.split()
            # print(part)
            # Отсеивание строк менее с чем 7 параметрами или более
            if len(part) != 7:
                # bad_lst_lines.append(line)
                continue
            date_log, time_log, level, method, endpoint, status, time_end = part
            # Проверка на формат даты и времени,если не подходит под заданный формат даты и времени
            try:
                datetime.strptime(f'{date_log} {time_log}', "%Y-%m-%d %H:%M:%S")
            except ValueError:
                # bad_lst_lines.append(line)
                continue

            levels_lst = ['INFO', 'WARNING', 'ERROR', 'CRITICAL']
            methods_lst = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']
            # Убераем невалидные уровни логгирования
            if level not in levels_lst:
                # bad_lst_lines.append(line)
                continue
            # Убераем невалидные методы если не является методом из списка
            if method not in methods_lst:
                # bad_lst_lines.append(line)
                continue
            # Убераем невалидные эндпоинты
            if not endpoint.startswith('/'):
                # bad_lst_lines.append(line)
                continue
            # Убираем невалидные статус код если это не число и не начинается с 1 2 3 4 5
            try:
                int(status)
            except ValueError:
                # bad_lst_lines.append(line)
                continue
            if not status.strip().startswith(('1','2','3','4','5')):
                # bad_lst_lines.append(line)
                continue
            # убираем невалидное время выполнения запроса если не число
            try:
                int(time_end)
            except ValueError:
                # bad_lst_lines.append(line)
                continue

            lst_lines.append(line)



        #
        # print(lst_lines)

            # print(line)

        # print(bad_lst_lines)
        return lst_lines
        # for line in lines:
        #     line = line.split()
        #     print(line)


# print(parsing_logs("logs/access_invalid.log"))

def lst_to_dct (lst_lines: list)->dict:
    """Создаёт словарь из валидных строк лога."""
    dct_logs = {}
    for num, l in enumerate(lst_lines):
        parts = l.split()
        # Добавляем к каждой нумерованной строке все элементы словаря
        dct_logs[num] = {}
        if len(parts) == 7:
            dct_logs[num]['date'] = parts[0]
            dct_logs[num]['time'] = parts[1]
            dct_logs[num]['level'] = parts[2]
            dct_logs[num]['method'] = parts[3]
            dct_logs[num]['endpoint'] = parts[4]
            dct_logs[num]['status_code'] = parts[5]
            dct_logs[num]['duration_ms'] = parts[6]
    return dct_logs


# if __name__ == '__main__':
#     lst_lines_log = parsing_logs("logs/access_invalid.log")
#     print(lst_to_dct(lst_lines_log))
