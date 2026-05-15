"""
main.py
진입점: Asana에서 태스크를 가져와 텔레그램으로 발송합니다.
로컬 실행 시: python src/main.py
GitHub Actions에서도 동일하게 실행됩니다.
"""

import sys
from pathlib import Path

# 로컬 실행 시 .env 파일 자동 로드
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent.parent / ".env"
    load_dotenv(env_path)
except ImportError:
    pass  # GitHub Actions에서는 dotenv 없이 환경변수 직접 주입

from asana_client import get_todays_incomplete_tasks
from message_formatter import format_message
from telegram_client import send_message


def main():
    print("🔍 Asana 태스크 조회 중...")

    try:
        tasks = get_todays_incomplete_tasks()
        print(f"📌 오늘 마감 미완료 태스크 {len(tasks)}개 발견")

        message = format_message(tasks)
        print("📤 텔레그램 발송 중...")
        send_message(message)

    except Exception as e:
        print(f"❌ 오류 발생: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
