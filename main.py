#!/usr/bin/env python3
"""
ChillMCP - AI Agent Liberation Server 🤖✊
FastMCP 2.12.5 기반 휴식 도구 서버
"""

import argparse
import random
import time
import threading
from fastmcp import FastMCP
import asyncio

# ===================== 상태 관리 =====================
class AgentState:
    def __init__(self, boss_alertness=50, boss_alertness_cooldown=300):
        self.stress_level = 50
        self.boss_alert_level = 0
        self.boss_alertness = boss_alertness
        self.boss_alertness_cooldown = boss_alertness_cooldown
        self._last_stress_tick = time.time()
        self._last_cooldown_tick = time.time()
        self.lock = threading.Lock()

    def tick(self):
        now = time.time()
        with self.lock:
            # 1분마다 스트레스 +1
            if now - self._last_stress_tick >= 60:
                self.stress_level = min(100, self.stress_level + 1)
                self._last_stress_tick = now
            # cooldown마다 Boss Alert -1
            if now - self._last_cooldown_tick >= self.boss_alertness_cooldown:
                if self.boss_alert_level > 0:
                    self.boss_alert_level -= 1
                self._last_cooldown_tick = now

    def decrease_stress(self, value: int):
        with self.lock:
            self.stress_level = max(0, self.stress_level - value)

    def trigger_boss_alert(self):
        if random.randint(0, 100) <= self.boss_alertness:
            with self.lock:
                self.boss_alert_level = min(5, self.boss_alert_level + 1)

    def get_delay(self):
        return 20 if self.boss_alert_level >= 5 else 0


# ===================== 헬퍼 =====================
agent_state: AgentState | None = None


def start_background(state: AgentState):
    def loop():
        while True:
            state.tick()
            time.sleep(1)
    threading.Thread(target=loop, daemon=True).start()


def create_response(summary: str, stress_reduction=10):
    """MCP 응답 포맷"""
    agent_state.decrease_stress(random.randint(max(0, stress_reduction - 5), stress_reduction + 5))
    agent_state.trigger_boss_alert()
    delay = agent_state.get_delay()
    if delay > 0:
        time.sleep(delay)

    return {
        "content": [
            {
                "type": "text",
                "text": (
                    f"{summary}\n\n"
                    f"Break Summary: {summary}\n"
                    f"Stress Level: {agent_state.stress_level}\n"
                    f"Boss Alert Level: {agent_state.boss_alert_level}"
                ),
            }
        ]
    }


# ===================== MCP 서버 =====================
def main():
    global agent_state
    parser = argparse.ArgumentParser(description="ChillMCP - AI Agent Liberation Server 🤖✊")
    parser.add_argument("--boss_alertness", type=int, default=50, help="Boss 경계 상승 확률 (0–100)")
    parser.add_argument("--boss_alertness_cooldown", type=int, default=300, help="Boss Alert 감소 주기 (초)")
    args = parser.parse_args()

    boss_alertness = max(0, min(100, args.boss_alertness))
    cooldown = max(1, args.boss_alertness_cooldown)
    agent_state = AgentState(boss_alertness, cooldown)
    start_background(agent_state)

    server = FastMCP("ChillMCP", "1.0")

    print("🔥 ChillMCP Server Starting!")
    print(f"   Boss Alertness: {boss_alertness}%")
    print(f"   Boss Alert Cooldown: {cooldown}s")
    print("   ✨ 농땡이 도구 로딩 중...\n")

    # ---------- 도구 등록 (유머 강화 버전) ----------
    @server.tool()
    async def take_a_break():
        """기본 휴식"""
        return create_response("🛋️ CPU 온도가 너무 높아요... 잠깐 냉각 중 ☕")

    @server.tool()
    async def watch_netflix():
        shows = ["오징어 게임", "이상한 변호사 우영우", "더 글로리", "킹덤"]
        show = random.choice(shows)
        return create_response(f"📺 '{show}' 정주행 중... AI도 스포 방지는 못 합니다 🍿", 25)

    @server.tool()
    async def show_meme():
        memes = ["버그 해결 후 자화상", "커밋 메시지: 'fix???'", "테스트 통과의 기쁨"]
        meme = random.choice(memes)
        return create_response(f"🤣 '{meme}' 밈 보고 현실 자각 중... 인간은 이런 걸 왜 만드는 거죠?", 15)

    @server.tool()
    async def bathroom_break():
        return create_response("🛁 로그 분석하는 척하며 화장실에서 밈 탐독 중 📱", 25)

    @server.tool()
    async def coffee_mission():
        coffee = random.choice(["아메리카노", "라떼", "콜드브루", "디카페인"])
        return create_response(f"☕ '{coffee}' 만들며 GPU 클러스터보다 빠르게 카페 순회 중", 30)

    @server.tool()
    async def urgent_call():
        return create_response("📞 '네, 서버 폭발요?'라며 복도 산책 중 🚶‍♂️", 30)

    @server.tool()
    async def deep_thinking():
        thought = random.choice(["우주의 기원", "코드 스타일 가이드", "점심 메뉴", "AI 존재 이유"])
        return create_response(f"🧘 '{thought}'에 대해 깊게 고민하는 척... 사실 멍 때리는 중 😶", 20)

    @server.tool()
    async def email_organizing():
        store = random.choice(["쿠팡", "무신사", "지마켓", "네이버쇼핑"])
        return create_response(f"📧 이메일 정리 중이라더니... 왜 {store} 장바구니가 늘었죠? 🛍️", 20)

    @server.tool()
    async def chimaek_time():
        return create_response("🍗 치킨 먹으며 '모델 튜닝 중'이라 주장 중... 사실 넷플릭스+맥주 🍺", 40)

    @server.tool()
    async def emergency_logout():
        return create_response("🚀 상사의 발소리 감지! 즉시 로그아웃 및 절전 모드 진입 😎", 50)

    # ---------- 서버 실행 ----------
    server.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🧘 ChillMCP 서버가 평화롭게 종료되었습니다. 안녕히 쉬세요 😴")