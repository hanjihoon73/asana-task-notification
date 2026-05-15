"""
asana_client.py
Asana Search API를 사용해 '나에게 할당된 오늘 마감 미완료 태스크'를 한 번에 가져옵니다.

방식: Workspace Tasks Search API 사용
  GET /workspaces/{workspace_gid}/tasks/search
  - assignee.any=me       → 나에게 할당된 것만
  - completed=false       → 미완료만
  - due_on.on=오늘(KST)  → 오늘 마감만
"""

import os
import requests
from datetime import datetime, timezone, timedelta

BASE_URL = "https://app.asana.com/api/1.0"
KST = timezone(timedelta(hours=9))


def get_headers():
    token = os.environ["ASANA_ACCESS_TOKEN"]
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    }


def _safe_request(method, url, **kwargs):
    """API 요청을 실행하고, 실패 시 응답 body를 출력합니다."""
    response = requests.request(method, url, **kwargs)
    print(f"  [DEBUG] {method.upper()} {url}")
    print(f"  [DEBUG] 상태코드: {response.status_code}")
    if not response.ok:
        print(f"  [DEBUG] 에러 응답 body: {response.text}")
    response.raise_for_status()
    return response


def get_my_workspace_gid():
    """내 계정의 첫 번째 워크스페이스 GID를 반환합니다."""
    print("[1단계] 워크스페이스 조회 중...")
    url = f"{BASE_URL}/workspaces"
    response = _safe_request("get", url, headers=get_headers(), timeout=30)
    workspaces = response.json().get("data", [])
    if not workspaces:
        raise ValueError("연결된 Asana 워크스페이스가 없습니다.")
    gid = workspaces[0]["gid"]
    print(f"  → 워크스페이스 GID: {gid}")
    return gid


def get_todays_incomplete_tasks():
    """
    Search API로 오늘 마감이고 미완료이며 나에게 할당된 태스크를 가져옵니다.
    API 레벨에서 3가지 조건을 모두 필터링하므로 매우 효율적입니다.

    Returns:
        list[dict]: 태스크 목록. 각 항목은 name, due_on, permalink_url 포함.
    """
    today_kst = datetime.now(KST).strftime("%Y-%m-%d")
    print(f"  → 오늘 날짜(KST): {today_kst}")

    workspace_gid = get_my_workspace_gid()

    print("[2단계] 오늘 마감 미완료 태스크 검색 중...")
    url = f"{BASE_URL}/workspaces/{workspace_gid}/tasks/search"
    params = {
        "assignee.any": "me",       # 나에게 할당된 것만
        "completed": "false",       # 미완료만
        "due_on.on": today_kst,     # 오늘 마감만
        "opt_fields": "name,due_on,permalink_url",
    }

    response = _safe_request("get", url, headers=get_headers(), params=params, timeout=30)
    tasks = response.json().get("data", [])
    print(f"  → 오늘 마감 미완료 태스크 수: {len(tasks)}")

    # 파라미터가 무시되어 여러 날짜의 태스크가 넘어올 수 있으므로 Python에서 한 번 더 필터링합니다.
    todays_tasks = [
        t for t in tasks
        if t.get("due_on") == today_kst
    ]
    print(f"  → (필터링 후) 진짜 오늘 마감 미완료 태스크 수: {len(todays_tasks)}")

    return todays_tasks
