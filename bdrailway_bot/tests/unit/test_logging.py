"""Secrets must not reach the log files."""

import httpx
import pytest
import respx
from loguru import logger

from bdrailway_bot.notifications.telegram import TelegramNotifier
from bdrailway_bot.utils.logging import get_logger, setup_logging


@pytest.fixture
def log_file(tmp_path):
    setup_logging("CRITICAL", tmp_path)
    yield tmp_path / "app.log"
    logger.remove()


def test_tracebacks_leave_out_variable_values(log_file):
    def sign_in(_secret):
        raise RuntimeError("site said no to 01712345678")

    saved = "-".join(["sentinel", "value"])
    try:
        sign_in(saved)
    except RuntimeError:
        get_logger("test").exception("Booking stopped")
    text = log_file.read_text(encoding="utf-8")
    assert "Booking stopped" in text
    assert "RuntimeError: site said no" in text
    assert "sentinel-value" not in text
    assert "01712345678" not in text


async def test_telegram_errors_leave_out_the_token(log_file):
    token = "123456789:" + "T" * 35
    with respx.mock:
        respx.post(url__startswith="https://api.telegram.org/").mock(
            side_effect=[httpx.Response(401), httpx.ConnectError(f"no route to bot{token}")]
        )
        await TelegramNotifier(token, "1").send("hi")
        await TelegramNotifier(token, "1").send("hi")
    text = log_file.read_text(encoding="utf-8")
    assert "HTTP 401" in text
    assert "ConnectError" in text
    assert "TTTT" not in text
