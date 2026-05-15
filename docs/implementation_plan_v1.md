# 아사나 태스크 알림 자동화 시스템 구현 계획 v1

## 개요

아사나(Asana)에서 **나에게 할당된 오늘 마감 미완료 태스크**를 자동으로 추출하여,
한국 시간 기준 **09:00 / 14:00 / 18:00**에 텔레그램으로 알림을 발송하는 자동화 시스템.

---

## 기술 스택

| 영역 | 기술 | 이유 |
|------|------|------|
| 스케줄 실행 | GitHub Actions (cron) | 무료, 클라우드, 기존 프로젝트 동일 방식 |
| 언어 | Python 3.11 | 빠른 개발, 풍부한 라이브러리 |
| Asana 연동 | REST API (requests) | 공식 SDK 불필요, 단순하고 직관적 |
| 알림 발송 | Telegram Bot API | 설정 5분, 무료, 안정적 |

---

## 시스템 아키텍처

```
GitHub Actions cron (UTC)
  ├─ 00:00 → KST 09:00
  ├─ 05:00 → KST 14:00
  └─ 09:00 → KST 18:00
       ↓
Python main.py 실행
  1. asana_client.py → Asana API → 오늘 마감 미완료 태스크 추출
  2. message_formatter.py → 텔레그램 메시지 포맷 생성
  3. telegram_client.py → Telegram Bot API → 메시지 발송
       ↓
텔레그램 메시지 수신
```

---

## 폴더 구조

```
asana-task-notification/
├── .github/
│   └── workflows/
│       └── notify.yml          # GitHub Actions 스케줄 워크플로우
├── src/
│   ├── asana_client.py         # Asana API 호출 (태스크 추출)
│   ├── telegram_client.py      # Telegram Bot API 호출 (메시지 발송)
│   ├── message_formatter.py    # 메시지 포맷 생성
│   └── main.py                 # 진입점
├── docs/
│   └── implementation_plan_v1.md
├── requirements.txt
├── .env.example
└── README.md
```

---

## 핵심 로직

### Asana 태스크 조회 조건
- `assignee=me` → 나에게 할당된 태스크만
- `completed=false` → 미완료 상태만
- `due_on=오늘 날짜(KST)` → 오늘 마감인 것만

### GitHub Actions Secrets
| 이름 | 설명 |
|------|------|
| `ASANA_ACCESS_TOKEN` | Asana 개인 액세스 토큰 |
| `TELEGRAM_BOT_TOKEN` | 텔레그램 봇 토큰 |
| `TELEGRAM_CHAT_ID` | 메시지 수신 Chat ID |
