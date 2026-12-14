from unittest.mock import Mock, call, patch

import requests

from purdue_courses import get_with_retry


def test_rate_limit_waits_then_retries_same_request():
    url = "https://boiler.tools/api/v1/courses/cs-24000/instructors"

    limited = requests.Response()
    limited.status_code = 429
    limited.headers["Retry-After"] = "10"

    success = requests.Response()
    success.status_code = 200

    actions = Mock()
    actions.get.side_effect = [limited, success]

    with patch("purdue_courses.client.time.sleep", new=actions.sleep):
        result = get_with_retry(actions, url)

    assert result is success
    assert actions.mock_calls == [
        call.get(url, params=None, timeout=15),
        call.sleep(10),
        call.get(url, params=None, timeout=15),
    ]