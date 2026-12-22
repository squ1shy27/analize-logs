from read_logs import parse_logs

def count_requests(file_name: str)->int:
    """Подсчет количества валидных запросов"""
    return len(parse_logs(file_name))

def count_requests_by_status(file_name: str)-> dict:
    """Подсчет каждого статус кода"""
    parsed_logs = parse_logs(file_name)
    status_counts = {}
    for record in parsed_logs:
        record = record['status_code']
        status_counts[record] = status_counts.get(record, 0) + 1
    return status_counts

def find_most_popular_endpoint(file_name: str)-> list[str]:
    """Поиск самого популярного эндопинта"""
    parsed_logs = parse_logs(file_name)
    popular_endpoints = []
    endpoints_counts = {}
    for record in parsed_logs:
        record = record['endpoint']
        endpoints_counts[record] = endpoints_counts.get(record, 0) + 1

    for endpoint_name, value in endpoints_counts.items():
        if endpoints_counts[endpoint_name] == max(list(endpoints_counts.values())):
            popular_endpoints.append(endpoint_name)
    # Возвращаю именно множество потому, что может быть несколько эндпоинтов с большим количеством использований
    return popular_endpoints


def find_average_time(file_name: str)-> float:
    """Поиск среднего времени ответа запроса"""
    parsed_logs = parse_logs(file_name)
    average_time = 0
    count_durations = 0
    for record in parsed_logs:
        record = record['duration_ms']
        count_durations += 1
        average_time += record

    return average_time / count_durations

# print(find_average_time('logs/test_access.log'))

def find_the_slowest(file_name: str)-> int:
    """Поиск самого медленного запроса"""
    parsed_logs = parse_logs(file_name)
    durations = []
    for record in parsed_logs:
        record = record['duration_ms']
        durations.append(record)
    return max(durations)
# print(find_the_slowest('logs/test_access.log'))