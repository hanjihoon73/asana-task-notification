"""
message_formatter.py
태스크 목록을 텔레그램 메시지 형식으로 변환합니다.
"""

from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
MAX_DISPLAY = 30  # 메시지에 표시할 최대 태스크 수


def format_message(tasks: list) -> str:
    """
    태스크 목록을 받아 텔레그램 메시지 문자열을 생성합니다.

    Args:
        tasks: asana_client에서 반환된 태스크 dict 목록

    Returns:
        str: 텔레그램에 발송할 메시지 텍스트
    """
    now = datetime.now(KST)
    hour = now.hour

    # 시간대별 인사말 (07:30, 12:30, 16:30)
    if hour < 10:
        greeting = "오전 9시 체크"
    elif hour < 14:
        greeting = "오후 2시 체크"
    else:
        greeting = "오후 6시 체크"

    today_str = now.strftime("%Y-%m-%d")

    if not tasks:
        return (
            f"✅ {greeting}\n"
            f"📅 {today_str}\n\n"
            f"오늘 마감 및 지연된 미완료 태스크가 없습니다!\n"
            f"수고하셨습니다."
        )

    total = len(tasks)
    display_tasks = tasks[:MAX_DISPLAY]
    remaining = total - MAX_DISPLAY

    lines = [
        f"📋 {greeting}",
        f"📅 {today_str}",
        f"",
        f"오늘 마감 및 지연된 미완료 태스크 {total}개:",
        f"",
    ]

    for idx, task in enumerate(display_tasks, start=1):
        name = task.get("name", "이름 없음")
        url = task.get("permalink_url", "")
        lines.append(f"{idx}. {name}")
        if url:
            lines.append(f"   🔗 {url}")
        
        # 태스크 사이사이에 한 줄 띄우기 (가독성 향상)
        if idx < len(display_tasks):
            lines.append("")

    if remaining > 0:
        lines.append(f"")
        lines.append(f"... 외 {remaining}개 더 있습니다.")

    lines.append("")
    lines.append("지금 바로 처리해보세요!")

    return "\n".join(lines)
