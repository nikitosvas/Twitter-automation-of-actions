from random import randint, random, randrange
from time import time, sleep
import json
import httpx
import asyncio
import random
from playwright.async_api import async_playwright, expect, BrowserContext, Page, Locator

from twitter_activ import check_logged_in, publish_post, close_popups, random_likes, random_scroll, random_follow
from utils import human_delay, human_type

LOCAL_API_BASE = "Your_ADS_Browser_API"  # Replace with your ADS browser API URL

def start_profile(profile_id: str, headless: int = 0) -> str:
    """Start an AdsPower profile and return WebSocket URL"""
    response = httpx.post(f"{LOCAL_API_BASE}/api/v2/browser-profile/start", json={
        "profile_id": profile_id,
        "last_opened_tabs": "1",
        "proxy_detection": "1",
        "headless": headless
    }, timeout=30)
    response.raise_for_status()
    data = response.json()
    if data.get("code") != 0:
        raise RuntimeError(f"Start error: {data.get('msg')}")
    return data["data"]["ws"]["puppeteer"]


def stop_profile(profile_id: str):
    """Stop and close AdsPower profile, with 3 attempts"""
    for i in range(3):
        try:
            httpx.post(
                f"{LOCAL_API_BASE}/api/v2/browser-profile/stop",
                json={"profile_id": profile_id},
                timeout=15
            )
            return
        except httpx.ReadTimeout:
            if i == 2:
                raise

async def process_account(p, acc):
    """Process a single account"""
    print(f"[INFO] Starting profile: {acc['name']}")
    ws_url = start_profile(acc["id"])

    # Connect to AdsPower profile
    browser = await p.chromium.connect_over_cdp(ws_url)
    context = browser.contexts[0]
    page = await context.new_page()

    await human_delay(4, 8)

    # Check if user is logged in
    if await check_logged_in(page):

        actions_list = []

        # Random number of posts to publish (0-2)
        num_posts = random.randint(0, 2)
        print(f"[INFO] Number of posts selected: {num_posts}")
        for _ in range(num_posts):
            actions_list.append(publish_post(page, acc))

        # Add other actions
        actions_list.append(random_scroll(page, min_scrolls=2, max_scrolls=7))
        actions_list.append(random_likes(page, max_likes=5))
        actions_list.append(random_follow(page))

        random.shuffle(actions_list)  # Shuffle the actions

        print("[INFO] Action order for this account:", [a.__name__ for a in actions_list])

        # Execute actions
        for action in actions_list:
            await human_delay(1.78, 6.98)
            await close_popups(page)  # Close popups if any
            await human_delay(0.86, 5.32)
            await action  # Perform the action

    else:
        print(f"[INFO] Skipping {acc['name']} (not logged in)")

    await human_delay(4, 8)
    await page.close()

    await human_delay(7, 10)
    # Stop AdsPower profile
    stop_profile(acc["id"])
    print(f"[INFO] Profile {acc['name']} stopped.")
    await asyncio.sleep(randint(7, 19))


async def main():
    """Main execution loop"""
    with open("data/accs.json", "r", encoding="utf-8") as f:
        accounts = json.load(f)["profiles"]

    async with async_playwright() as p:
        for acc in accounts:
            await process_account(p, acc)


if __name__ == "__main__":
    asyncio.run(main())
