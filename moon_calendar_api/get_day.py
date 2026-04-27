from datetime import date

from bs4 import BeautifulSoup
import requests
from requests import Response
from requests.exceptions import ReadTimeout, RequestException

from .error import MoonCalendarError

_link: str = "https://horoscopes.rambler.ru/moon/calendar/{calendar_date}/"

_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Connection": "close",
}

def get_day(calendar_date: date = date.today(), timeout: int = 15) -> BeautifulSoup:
    """Вернуть объект BeautifulSoup."""
    if not isinstance(calendar_date, date):
        raise MoonCalendarError("Attribute calendar_date must be a date.")

    url = _link.format(calendar_date=calendar_date)

    try:
        resp: Response = requests.get(url, headers=_HEADERS, timeout=timeout)
    except ReadTimeout:
        raise MoonCalendarError(f"Timeout while loading info for date '{calendar_date}'.")
    except RequestException as e:
        raise MoonCalendarError(f"Request error: {e}")

    if resp.status_code != 200:
        raise MoonCalendarError(f"Error status code: {resp.status_code}")

    content = resp.content
    resp.close()

    return BeautifulSoup(content, "html.parser")
