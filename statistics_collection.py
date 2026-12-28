from read_logs import parse_logs

def count_requests(file_name: str)->int:
    """Подсчет количества валидных запросов"""
    return len(parse_logs(file_name))

def count_requests_by_status(file_name: str)-> dict | None:
    """Подсчет каждого статус кода"""
    parsed_logs = parse_logs(file_name)
    if not parsed_logs:
        return None
    status_counts = {}
    for record in parsed_logs:
        record_status_code = record['status_code']
        status_counts[record_status_code] = status_counts.get(record_status_code, 0) + 1
    return status_counts

def find_most_popular_endpoint(file_name: str)-> set[str] | None:
    """Поиск самого популярного эндопинта"""
    parsed_logs = parse_logs(file_name)
    if not parsed_logs:
        return None
    popular_endpoints = set()
    endpoints_counts = {}
    for record in parsed_logs:
        record_endpoint = record['endpoint']
        endpoints_counts[record_endpoint] = endpoints_counts.get(record_endpoint, 0) + 1

    for endpoint_name, value in endpoints_counts.items():
        if endpoints_counts[endpoint_name] == max(list(endpoints_counts.values())):
            popular_endpoints.add(endpoint_name)
    # Возвращаю именно множество потому, что может быть несколько эндпоинтов с большим количеством использований
    return popular_endpoints


def find_average_time(file_name: str)-> float   | None:
    """Поиск среднего времени ответа запроса"""
    parsed_logs = parse_logs(file_name)
    if not parsed_logs:
        return None
    average_time = 0
    count_durations = 0
    for record in parsed_logs:
        count_durations += 1
        average_time += record['duration_ms']

    return average_time / count_durations



def find_the_slowest(file_name: str)-> list[dict] | None:
    """Поиск самого медленного запроса"""
    parsed_logs = parse_logs(file_name)
    if not parsed_logs:
        return None
    endpoints = []
    max_duration = max(record['duration_ms'] for record in parsed_logs)
    for second_record in parsed_logs:
        if second_record['duration_ms'] == max_duration:
            endpoints.append(second_record)
    return endpoints

def calculate_precent(file_name: str, status_code_begin: int=5, level: str='ERROR')-> float | None:
    """Функция для подсчета процент запросов с ошибкой по 500 статус коду"""
    parsed_logs = parse_logs(file_name)
    if not parsed_logs:
        return None
    count_errors = 0
    for record in parsed_logs:
        if str(record['status_code']).startswith(str(status_code_begin))  and record['level'] == level:
            count_errors += 1
    return round(count_errors / len(parsed_logs) * 100, 2)


