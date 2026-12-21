from read_logs import parse_logs

def count_requests(file_name):
    """Подсчет количества валидных запросов"""
    return len(parse_logs(file_name))

def count_requests_by_status(file_name):
    """Подсчет каждого статус кода"""
    parsed_logs = parse_logs(file_name)

    status_counts = {}
    for record in parsed_logs:
        record = record['status_code']
        status_counts[record] = status_counts.get(record, 0) + 1
    return status_counts




