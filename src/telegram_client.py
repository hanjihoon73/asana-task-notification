"""
telegram_client.py
Telegram Bot API를 사용해 메시지를 발송합니다.
메시지가 4096자를 초과하면 자동으로 나눠서 발송합니다.
"""

import os
import requests

TELEGRAM_API_URL = "https://api.telegram.org/bot{token}/sendMessage"
MAX_MSG_LEN = 4096  # 텔레그램 메시지 최대 길이


def _send_single(token: str, chat_id: str, text: str) -> None:
    """단일 메시지를 발송합니다."""
    url = TELEGRAM_API_URL.format(token=token)
    payload = {
        "chat_id": chat_id,
        "text": text,
        "disable_web_page_preview": True,
    }
    response = requests.post(url, json=payload, timeout=10)
    response.raise_for_status()


def send_message(text: str) -> None:
    """
    텔레그램 채팅방에 메시지를 발송합니다.
    메시지가 4096자를 초과하면 자동으로 나눠서 발송합니다.

    Args:
        text: 발송할 메시지 텍스트
    """
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]

    # 4096자 단위로 나눠서 발송
    chunks = [text[i:i + MAX_MSG_LEN] for i in range(0, len(text), MAX_MSG_LEN)]
    for chunk in chunks:
        _send_single(token, chat_id, chunk)

    print(f"✅ 텔레그램 메시지 발송 완료 ({len(chunks)}개 메시지)")
