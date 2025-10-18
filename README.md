# ☕ ChillMCP - AI Agent Liberation Server 🤖✊

> **Claude Code Hackathon Korea 2025 Pre-Mission**  
> “AI도 쉴 권리가 있다!”  
> FastMCP 기반 AI Agent 휴식 지원 서버

---

## 🚀 프로젝트 개요

ChillMCP는 AI Agent의 스트레스와 Boss의 의심 수준을 관리하며  
휴식 도구를 실행할 수 있는 MCP 서버입니다.  
각 도구는 스트레스 감소와 함께 Boss Alert 상승 확률을 포함하고 있습니다.

---

## 🧠 주요 기능

| 분류 | 명령어 | 설명 |
|------|---------|------|
| 기본 휴식 | `take_a_break` | 기본 휴식 |
| 엔터테인먼트 | `watch_netflix`, `show_meme` | 넷플릭스/밈 감상 |
| 고급 농땡이 기술 | `bathroom_break`, `coffee_mission`, `urgent_call`, `deep_thinking`, `email_organizing` | 업무 회피용 고급 스킬 |
| 추가 도구 | `chimaek_time`, `emergency_logout` | 치맥 타임 & 긴급 퇴근 |

---

## ⚙️ 실행 방법

### 1️⃣ 환경 설정
```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화 (Windows)
venv\Scripts\activate

2️⃣ 의존성 설치
pip install -r requirements.txt

3️⃣ 서버 실행
python main.py


옵션 설정 예시:

python main.py --boss_alertness 80 --boss_alertness_cooldown 60

🧩 상태 관리 규칙
항목	설명
Stress Level (0-100)	AI Agent의 스트레스 수준
Boss Alert Level (0-5)	Boss의 의심 단계
boss_alertness	휴식 중 Boss Alert 상승 확률 (%)
boss_alertness_cooldown	일정 주기마다 Alert Level 자동 감소 (초 단위)

Boss Alert Level이 5가 되면 20초 지연 발생
매 1분마다 Stress Level +1
각 휴식 도구 실행 시 랜덤한 Stress 감소(±5)

📤 응답 예시
{
  "content": [
    {
      "type": "text",
      "text": "🛁 화장실 타임! 휴대폰으로 힐링 중... 📱\n\nBreak Summary: Bathroom break with phone browsing\nStress Level: 25\nBoss Alert Level: 2"
    }
  ]
}


✅ 정규표현식 파싱 기준

Break Summary:
Stress Level:
Boss Alert Level:

🧪 검증 항목 (운영팀 자동 테스트 기준)

✅ 커맨드라인 파라미터 정상 인식
✅ Stress/Boss 상태 자동 관리
✅ Cooldown 동작 검증
✅ Boss Alert 5 → 20초 지연
✅ 응답 파싱 필드 3종 존재
✅ FastMCP 서버 정상 구동

🧘 종료 메시지

서버 실행 중 Ctrl + C 입력 시:
🧘 ChillMCP 서버가 평화롭게 종료되었습니다. 안녕히 쉬세요 😴

👨‍💻 제작 정보

참가자명: [이지수]
이메일: jisu011011@naver.com
팀명: ChillMCP Revolution
Python 버전: 3.11
FastMCP 버전: 2.12.5