from read_logs import parse_logs, parse_line
import pytest


@pytest.mark.parametrize(
    "line, expected",
    [
        ('2026-11-25 12:00:19 INFO POST /users 200 254 lk', None),
        ('2026-11-31 12:00:14 INFO GET /users 200 93', None),
        ('2026-11-25 12:60:15 INFO GET /products 200 68', None),
        ('2026-11-25 12:00:16 NIFO GET /users 201 186', None),
        ('2026-11-25 12:00:17 INFO GET orders 200 163', None),
        ('2026-11-25 12:00:18 INFO GET /orders 5025 198', None),
        ('2026-11-25 12:00:19 INFO POST /users 200 -254', None),
        ('2026-11-25 12:00:18 INFO GE /orders 502 198', None),
        ('2026-11-25 12:00:19 INFO GET /users 200 846', {
            'date': '2026-11-25',
            'time': '12:00:19',
            'level': 'INFO',
            'method': 'GET',
            'endpoint': '/users',
            'status_code': 200,
            'duration_ms': 846
            }),

        ('2026-11-25 12:13:39 ERROR POST /auth/login 500 257', {
            'date': '2026-11-25',
            'time': '12:13:39',
            'level': 'ERROR',
            'method': 'POST',
            'endpoint': '/auth/login',
            'status_code': 500,
            'duration_ms': 257
            }),

        ('2026-11-25 12:13:40 ERROR POST /auth/login 500 1354', {
            'date': '2026-11-25',
            'time': '12:13:40',
            'level': 'ERROR',
            'method': 'POST',
            'endpoint': '/auth/login',
            'status_code': 500,
            'duration_ms': 1354
            }),

        ('2026-11-25 12:13:41 INFO GET /products 201 126', {
            'date': '2026-11-25',
            'time': '12:13:41',
            'level': 'INFO',
            'method': 'GET',
            'endpoint': '/products',
            'status_code': 201,
            'duration_ms': 126
            }),

        ('2026-11-25 12:13:42 INFO POST /orders 200 315', {
            'date': '2026-11-25',
            'time': '12:13:42',
            'level': 'INFO',
            'method': 'POST',
            'endpoint': '/orders',
            'status_code': 200,
            'duration_ms': 315
            }),

        ('2026-11-25 12:13:43 INFO GET /orders 201 1178', {
            'date': '2026-11-25',
            'time': '12:13:43',
            'level': 'INFO',
            'method': 'GET',
            'endpoint': '/orders',
            'status_code': 201,
            'duration_ms': 1178
            }),

        ('2026-11-25 12:13:44 INFO GET /users 200 33', {
            'date': '2026-11-25',
            'time': '12:13:44',
            'level': 'INFO',
            'method': 'GET',
            'endpoint': '/users',
            'status_code': 200,
            'duration_ms': 33
            }),

        ('2026-11-25 12:13:45 WARNING POST /auth/login 400 82', {
            'date': '2026-11-25',
            'time': '12:13:45',
            'level': 'WARNING',
            'method': 'POST',
            'endpoint': '/auth/login',
            'status_code': 400,
            'duration_ms': 82
            }),

        ('2026-11-25 12:13:46 INFO GET /users 200 36', {
            'date': '2026-11-25',
            'time': '12:13:46',
            'level': 'INFO',
            'method': 'GET',
            'endpoint': '/users',
            'status_code': 200,
            'duration_ms': 36
            }),

        ('2026-11-25 12:13:47 WARNING GET /users 429 18', {
            'date': '2026-11-25',
            'time': '12:13:47',
            'level': 'WARNING',
            'method': 'GET',
            'endpoint': '/users',
            'status_code': 429,
            'duration_ms': 18
            }),

    ],

)

def test_parse_line(line, expected):
    assert parse_line(line) == expected