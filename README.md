# Asana 태스크 알림 자동화

아사나에서 **오늘 마감이고 미완료 상태인 태스크**를 매일 3회 텔레그램으로 알려주는 자동화 시스템입니다.

## 알림 시간

| 알림 | KST | UTC (GitHub Actions 기준) |
|------|-----|--------------------------|
| 오전 체크 | 09:00 | 00:00 |
| 오후 체크 | 14:00 | 05:00 |
| 저녁 체크 | 18:00 | 09:00 |

## 사전 준비

### 1. Asana 토큰 발급
1. [Asana](https://app.asana.com) 로그인
2. 우측 상단 프로필 → **내 프로필 설정** → **앱** 탭
3. **새 토큰 만들기** → 복사

### 2. Telegram Bot 생성
1. 텔레그램에서 **@BotFather** 검색
2. `/newbot` 명령어 입력 → 봇 이름 입력 → **토큰 복사**
3. 생성한 봇에게 아무 메시지 전송
4. 아래 URL에서 `chat_id` 확인:
   ```
   https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates
   ```

### 3. GitHub Secrets 등록
저장소 → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

| Secret 이름 | 값 |
|-------------|-----|
| `ASANA_ACCESS_TOKEN` | Asana PAT |
| `TELEGRAM_BOT_TOKEN` | 텔레그램 봇 토큰 |
| `TELEGRAM_CHAT_ID` | 텔레그램 Chat ID |

## 로컬 테스트 방법

```bash
# 1. 패키지 설치
pip install -r requirements.txt

# 2. 환경변수 파일 생성
copy .env.example .env
# .env 파일을 열어 실제 값으로 수정

# 3. 실행
python src/main.py
```

## 폴더 구조

```
asana-task-notification/
├── .github/workflows/notify.yml   # 스케줄 워크플로우
├── src/
│   ├── asana_client.py            # Asana API 호출
│   ├── telegram_client.py         # 텔레그램 발송
│   ├── message_formatter.py       # 메시지 포맷
│   └── main.py                    # 진입점
├── docs/
│   └── implementation_plan_v1.md
├── .env.example                   # 환경변수 예시
├── requirements.txt
└── README.md
```
