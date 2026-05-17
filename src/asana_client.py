"""
asana_client.py
오늘 마감인 태스크 및 지연된(overdue) 미완료 태스크를 모두 가져옵니다.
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
    print("[1단계] 워크스페이스 조회 중...")
    url = f"{BASE_URL}/workspaces"
    response = _safe_request("get", url, headers=get_headers(), timeout=30)
    workspaces = response.json().get("data", [])
    if not workspaces:
        raise ValueError("연결된 Asana 워크스페이스가 없습니다.")
    gid = workspaces[0]["gid"]
    print(f"  → 워크스페이스 GID: {gid}")
    return gid


def get_my_user_gid():
    print("[2단계] 사용자 정보 조회 중...")
    url = f"{BASE_URL}/users/me"
    response = _safe_request("get", url, headers=get_headers(), timeout=30)
    gid = response.json()["data"]["gid"]
    print(f"  → 사용자 GID: {gid}")
    return gid


def get_user_task_list_gid(user_gid, workspace_gid):
    print("[3단계] User Task List GID 조회 중...")
    url = f"{BASE_URL}/users/{user_gid}/user_task_list"
    params = {"workspace": workspace_gid}
    response = _safe_request("get", url, headers=get_headers(), params=params, timeout=30)
    gid = response.json()["data"]["gid"]
    print(f"  → Task List GID: {gid}")
    return gid


def get_todays_incomplete_tasks():
    """
    모든 미완료 태스크를 가져온 뒤, 마감일이 오늘이거나 이미 지난(지연된) 태스크만 필터링합니다.

    Returns:
        list[dict]: 태스크 목록
    """
    today_kst = datetime.now(KST).strftime("%Y-%m-%d")
    print(f"  → 오늘 날짜(KST): {today_kst}")

    workspace_gid = get_my_workspace_gid()
    user_gid = get_my_user_gid()
    task_list_gid = get_user_task_list_gid(user_gid, workspace_gid)

    print("[4단계] 미완료 태스크 목록 조회 중 (페이지네이션)...")
    url = f"{BASE_URL}/user_task_lists/{task_list_gid}/tasks"
    
    all_tasks = []
    params = {
        "completed_since": "now",   # 미완료 태스크만
        "opt_fields": "name,due_on,permalink_url",
        "limit": 100,
    }

    # 페이지네이션 순회 (미완료 태스크가 100개가 넘어도 누락 없도록 방지)
    while True:
        response = _safe_request("get", url, headers=get_headers(), params=params, timeout=30)
        data = response.json()
        all_tasks.extend(data.get("data", []))

        next_page = data.get("next_page")
        if not next_page:
            break
        params["offset"] = next_page["offset"]

    print(f"  → 전체 미완료 태스크 수: {len(all_tasks)}")

    # 마감일이 오늘(today_kst)이거나 이미 지난 태스크들만 필터링
    # due_on 값이 존재하고, 그 값이 오늘 날짜보다 작거나 같으면 마감일이 지났거나 오늘인 것
    target_tasks = [
        t for t in all_tasks
        if t.get("due_on") and t.get("due_on") <= today_kst
    ]
    
    # 마감일 순서대로 정렬 (오래된 것부터)
    target_tasks.sort(key=lambda x: x["due_on"])
    
    print(f"  → 대상(오늘+지연) 태스크 수: {len(target_tasks)}")

    return target_tasks
