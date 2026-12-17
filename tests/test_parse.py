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
    ],

)

def test_parse_line(line, expected):
    assert parse_line(line) == expected