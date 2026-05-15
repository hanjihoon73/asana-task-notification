# 🚀 아사나 태스크 자동 알림 봇 설정 매뉴얼

이 매뉴얼은 매일(09:00, 14:00, 18:00) 내 아사나의 **"오늘 마감인 미완료 태스크"**를 텔레그램으로 알려주는 봇을 세팅하는 방법입니다. 
개발을 전혀 몰라도 아래 순서대로만 따라 하시면 10분 안에 완성할 수 있습니다! 😊

---

## 📋 요약: 우리가 준비해야 할 3가지 암호(토큰)
이 알림 봇을 나만의 계정으로 연결하려면 다음 3가지 정보가 필요합니다. 메모장을 하나 열어두고 아래 값들을 얻을 때마다 복사해 두세요.

1. **`ASANA_ACCESS_TOKEN`**: 아사나에 접근할 수 있는 열쇠
2. **`TELEGRAM_BOT_TOKEN`**: 내 텔레그램 봇을 조종할 수 있는 열쇠
3. **`TELEGRAM_CHAT_ID`**: 메시지를 받을 내 텔레그램 채팅방 번호

---

## 1단계: Asana 토큰 발급받기 (`ASANA_ACCESS_TOKEN`)

아사나 시스템이 "아! 이 사람이 로그인해서 내 태스크를 확인하는구나"라고 알 수 있게 해주는 암호입니다.

1. Asana 데스크톱에 로그인합니다.
2. 우측 상단의 **내 프로필 사진**을 클릭하고 **[설정]** 메뉴로 들어갑니다.
3. 상단 탭 중에서 **[앱]** 탭을 클릭합니다.
4. 화면 가장 아래로 스크롤을 내려서 **[개발자 콘솔 보기 ↗]** 링크를 클릭합니다.
5. 새 탭이 열리면, 화면 맨 아래에 있는 **[+ 새 토큰 생성]** 버튼을 누릅니다.
6. Token Name(이름)에 `미완료 태스크 알림봇` 등 알아보기 쉬운 이름을 적고 하단의 약관동의 체크 후 **[토큰 생성]** 버튼을 누릅니다.
7. 화면에 긴 영어/숫자 조합이 나옵니다. **이 창을 닫으면 다시는 볼 수 없으니 반드시 복사해서 메모장에 붙여놓으세요.**

> 🎉 **첫 번째 열쇠(`ASANA_ACCESS_TOKEN`) 획득 완료!**

---

## 2단계: 텔레그램 봇 만들기 (`TELEGRAM_BOT_TOKEN`)

나에게 메시지를 보내줄 전용 비서(봇)를 만드는 과정입니다.

1. 스마트폰이나 PC의 **텔레그램 앱**을 엽니다.
2. 검색창(돋보기 모양)에 `@BotFather` 라고 검색합니다. (파란색 공식 인증 마크가 있는 계정입니다)
3. BotFather 채팅방에 들어가서 아래 쪽에 있는 **[시작(Start)]** 버튼을 누릅니다.
4. 채팅창에 `/newbot` 이라고 입력하고 전송합니다.
5. 봇의 **이름**을 입력하라고 나옵니다. 원하는 이름을 편하게 적으세요. (예: `제이슨 아사나 비서`)
6. 이번엔 봇의 **아이디(Username)**를 영어로 입력하라고 나옵니다. 
   - **주의사항**: 반드시 마지막이 `bot`이나 `_bot`으로 끝나야 합니다. (예: `jason_asana_0515_bot`)
7. 성공적으로 만들어졌다는 메시지와 함께 `Use this token to access the HTTP API:` 아래에 긴 문자가 나옵니다. (예: `8977871335:AAFNIYs9h95...`)
8. 이 긴 문자를 클릭해서 복사한 뒤 메모장에 붙여넣습니다.

> 🎉 **두 번째 열쇠(`TELEGRAM_BOT_TOKEN`) 획득 완료!**

---

## 3단계: 내 텔레그램 채팅방 번호 확인하기 (`TELEGRAM_CHAT_ID`)

봇이 나에게만 조용히 메시지를 보내기 위해서는 내 채팅방의 고유 번호를 알아야 합니다.

1. 방금 텔레그램에서 만든 **내 봇을 검색**해서 채팅방으로 들어갑니다. (BotFather 메시지에 파란색으로 링크된 주소 `t.me/내봇아이디`를 클릭해도 됩니다)
2. 하단의 **[시작(Start)]** 버튼을 누릅니다.
3. 봇에게 "안녕" 등 **아무 메시지나 2~3번 전송**합니다. (이 과정을 꼭 해야 고유 번호가 생성됩니다!)
4. PC 브라우저(크롬 등) 주소창에 아래의 링크를 복사해서 붙여넣습니다.
   단, `<내봇토큰>` 부분은 2단계에서 발급받은 **본인의 봇 토큰(TELEGRAM_BOT_TOKEN)**으로 바꿔서 접속해야 합니다.
   `https://api.telegram.org/bot<내봇토큰>/getUpdates`
   *(예시: `https://api.telegram.org/bot8977871335:AAFNIYs9h95.../getUpdates`)*
5. 접속하면 알 수 없는 영어와 기호들이 뜰 텐데, 당황하지 마시고 화면에서 `"chat":{"id":숫자` 부분을 찾습니다.
6. 이 **`id":`** 뒤에 있는 **숫자(예: 123456789)**만 복사해서 메모장에 붙여넣습니다.

> 🎉 **세 번째 열쇠(`TELEGRAM_CHAT_ID`) 획득 완료!**

---

## 4단계: 담당자(개발자)에게 전달하기

정말 고생 많으셨습니다! 이제 메모장에 적어둔 3가지 정보를 프로젝트 담당자(또는 개발자)에게 전달해주시면, 봇 세팅이 완료되어 매일 알아서 알림이 오기 시작할 것입니다.

```text
[전달해 주실 내용 예시]
1. ASANA_ACCESS_TOKEN: 2/11913...
2. TELEGRAM_BOT_TOKEN: 89778...
3. TELEGRAM_CHAT_ID: 6749...
```

<br><br><br>

---
---

# 🚀 Asana Task Automated Notification Bot Setup Manual

This manual explains how to set up a bot that sends your **"incomplete tasks due today"** from Asana to your Telegram every day (at 09:00, 14:00, and 18:00). 
Even if you have no programming experience, you can complete the setup in under 10 minutes by following these steps! 😊

---

## 📋 Summary: The 3 Tokens You Need
To connect this notification bot to your personal account, you will need the following 3 pieces of information. Please keep a notepad open and copy these values as you obtain them.

1. **`ASANA_ACCESS_TOKEN`**: The key to access your Asana.
2. **`TELEGRAM_BOT_TOKEN`**: The key to control your Telegram bot.
3. **`TELEGRAM_CHAT_ID`**: The unique ID of the Telegram chat where you will receive messages.

---

## Step 1: Get Your Asana Token (`ASANA_ACCESS_TOKEN`)

This password allows the Asana system to know, "Ah! This is you logging in to check your tasks."

1. Log in to the Asana Desktop app.
2. Click your **profile picture** in the top right corner and go to the **[Settings]** menu.
3. From the top tabs, click the **[Apps]** tab.
4. Scroll to the very bottom of the screen and click the **[Manage Developer Apps ↗]** link.
5. Once a new tab opens, click the **[+ Create new token]** button at the bottom of the screen.
6. Enter an easily recognizable name in the Token Name field (e.g., `Incomplete Task Notification Bot`), check the terms agreement at the bottom, and click the **[Create token]** button.
7. A long combination of letters and numbers will appear on the screen. **You will never see this again once you close this window, so be sure to copy and paste it into your notepad.**

> 🎉 **First Key (`ASANA_ACCESS_TOKEN`) Acquired!**

---

## Step 2: Create a Telegram Bot (`TELEGRAM_BOT_TOKEN`)

This is the process of creating a dedicated assistant (bot) that will send you messages.

1. Open the **Telegram app** on your smartphone or PC.
2. In the search bar (magnifying glass icon), type `@BotFather`. (Look for the account with the official blue checkmark).
3. Enter the BotFather chat and click the **[Start]** button at the bottom.
4. Type `/newbot` in the chat and send it.
5. It will ask you to enter a **name** for your bot. Type any name you like. (e.g., `Jason's Asana Assistant`)
6. Next, it will ask for a **Username** for your bot in English. 
   - **Note**: It MUST end with `bot` or `_bot`. (e.g., `jason_asana_0515_bot`)
7. Along with a success message, you will see a long string of text under `Use this token to access the HTTP API:`. (e.g., `8977871335:AAFNIYs9h95...`)
8. Click or copy this long text and paste it into your notepad.

> 🎉 **Second Key (`TELEGRAM_BOT_TOKEN`) Acquired!**

---

## Step 3: Find Your Telegram Chat ID (`TELEGRAM_CHAT_ID`)

For the bot to send messages privately to you, it needs to know the unique ID of your chat room.

1. **Search for the bot you just created** in Telegram and enter the chat room. (You can also click the blue link `t.me/yourbotusername` provided in the BotFather's message).
2. Click the **[Start]** button at the bottom.
3. Send **2 to 3 random messages** (like "Hello") to the bot. (You MUST do this to generate your unique ID!)
4. Copy and paste the following link into the address bar of your PC web browser (like Chrome).
   However, you must replace the `<YourBotToken>` part with the **Telegram Bot Token** you received in Step 2.
   `https://api.telegram.org/bot<YourBotToken>/getUpdates`
   *(Example: `https://api.telegram.org/bot8977871335:AAFNIYs9h95.../getUpdates`)*
5. When you access the page, you might see a jumble of English words and symbols. Don't panic; just look for the part that says `"chat":{"id":number` on the screen.
6. Copy ONLY the **number** (e.g., `123456789`) that comes after **`id":`** and paste it into your notepad.

> 🎉 **Third Key (`TELEGRAM_CHAT_ID`) Acquired!**

---

## Step 4: Deliver to Your Manager (Developer)

Great job! Now, simply pass the 3 pieces of information you saved in your notepad to your project manager (or developer). Once the bot is set up, you will start receiving automated notifications every day.

```text
[Example of What to Send]
1. ASANA_ACCESS_TOKEN: 2/11913...
2. TELEGRAM_BOT_TOKEN: 89778...
3. TELEGRAM_CHAT_ID: 6749...
```
