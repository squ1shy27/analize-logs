from read_logs import parse_logs
from statistics_collection import count_requests, count_requests_by_status, find_most_popular_endpoint, find_average_time, find_the_slowest, calculate_precent

file_name = 'logs/test_access.log'
if __name__ == "__main__":
    print(parse_logs(file_name))
    print(count_requests(file_name))
    print(count_requests_by_status(file_name))
    print(find_most_popular_endpoint(file_name))
    print(find_average_time(file_name))
    print(find_the_slowest(file_name))
    print(calculate_precent(file_name))