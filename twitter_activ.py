from utils import human_type, human_delay
import asyncio
import json
import random
from playwright.async_api import Page

# --- Utils ---

async def human_delay(min_delay: float, max_delay: float):
    """Random sleep between actions to simulate human-like pauses"""
    await asyncio.sleep(random.uniform(min_delay, max_delay))


# --- Post Management ---

def get_x_post(profile_name: str):
    """
    Get a post from JSON file for a given profile.
    Each profile has its own JSON with posts.

    JSON structure example:
    {
        "posts": [
            {"text": "Hello world!", "posted": false},
            {"text": "Another post", "posted": true}
        ]
    }
    """
    file_path = f"data/posts_x/{profile_name}.json"  # <- put your JSON path here
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Get all unposted posts
    unposted = [p for p in data["posts"] if not p["posted"]]
    if not unposted:
        return None  # All posts already published

    post = random.choice(unposted)
    post["posted"] = True  # Mark as published

    # Save updated JSON
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return post["text"]


# --- X/Twitter Automation ---

async def check_logged_in(page: Page) -> bool:
    """Check if user is logged in on Twitter/X"""
    await human_delay(5.34, 8.34)

    try:
        await page.goto("https://x.com/home", wait_until="domcontentloaded")
        await human_delay(3.78, 6)

        # Check if "Post" button exists
        button = await page.query_selector('a[data-testid="SideNav_NewTweet_Button"]')
        if button:
            print("[INFO] ✅ User is logged in")
            return True
        else:
            print("[WARN] ❌ User is NOT logged in")
            return False
    except Exception as e:
        print(f"[ERROR] Failed to check login: {e}")
        return False


async def close_popups(page: Page):
    """Close possible modals/popups and notifications"""
    selectors = [
        'div[role="dialog"] button:has-text("Got it")',
        'div[role="dialog"] button:has-text("Not now")',
        'div[role="dialog"] button:has-text("Keep less relevant ads")',
        'div[role="dialog"] div[aria-label="Close"]',
        'div[role="dialog"] svg[aria-label="Close"]'
    ]
    for sel in selectors:
        await human_delay(0.3, 0.8)
        try:
            popup = await page.query_selector(sel)
            if popup:
                await popup.click()
                await asyncio.sleep(random.uniform(0.5, 1.5))
        except Exception:
            continue


async def random_scroll(page: Page, min_scrolls=2, max_scrolls=5):
    """Perform smooth random scrolling"""
    for _ in range(random.randint(min_scrolls, max_scrolls)):
        total_delta = random.randint(400, 900)
        steps = random.randint(3, 8)
        step_delta = total_delta // steps

        for _ in range(steps):
            await page.mouse.wheel(0, step_delta)
            await page.wait_for_timeout(random.randint(50, 160))

        await page.wait_for_timeout(random.randint(900, 3500))

    print("[INFO] Smooth scrolling finished")


async def random_likes(page: Page, max_likes=3):
    """Like random posts"""
    like_buttons = await page.locator('[data-testid="like"]').all()
    if not like_buttons:
        print("[INFO] No likeable posts on screen")
        return

    to_like = random.sample(like_buttons, min(len(like_buttons), random.randint(1, max_likes)))
    for btn in to_like:
        try:
            await btn.scroll_into_view_if_needed()

            if await btn.is_visible() and await btn.is_enabled():
                await btn.click()
                await page.wait_for_timeout(random.randint(2500, 7000))
                print("[INFO] Liked a post 👍")
            else:
                print("[WARN] Like button not available")

        except Exception as e:
            print(f"[WARN] Could not like a post: {e}")


async def publish_post(page: Page, acc: dict):
    """Publish a post on X/Twitter"""
    text = get_x_post(acc["name"])
    if not text:
        print(f"[INFO] No posts for {acc['name']}")
        return

    print(f"[INFO] Publishing post: {text[:30]}...")

    await human_delay(1.3, 1.34)

    await close_popups(page)
    await human_delay(2.3, 3.12)

    await page.get_by_test_id('SideNav_NewTweet_Button').click()
    await page.wait_for_selector('div[role="textbox"]')

    await human_delay(3.03, 4.78)

    text_area = page.get_by_test_id("tweetTextarea_0").first
    await text_area.click()
    await human_type(text_area, text)

    await human_delay(0.7, 1.46)

    dropdown = page.locator('[role="listbox"]')
    if await dropdown.count() > 0:
        print("[INFO] Dropdown detected (@suggestions) — closing it")
        await page.keyboard.press("Escape")
        await asyncio.sleep(0.5)
    else:
        print("[INFO] No dropdown, publishing immediately")

    await human_delay(0.5, 0.96)

    await page.get_by_test_id('tweetButton').click()
    await asyncio.sleep(0.5)

    print(f"[INFO] ✅ Post published for {acc['name']}")
    await human_delay(5.76, 12.53)


async def random_follow(page: Page, home_url="https://x.com/home", max_follow=3):
    """Follow random users from file"""
    users_file = r"data/for_subscribe.txt"  # <- put your users list here

    try:
        with open(users_file, "r", encoding="utf-8") as f:
            users = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("[WARN] Users file not found")
        return

    if not users:
        print("[INFO] No users to follow")
        return

    num_to_follow = random.randint(0, min(max_follow, len(users)))
    if num_to_follow == 0:
        print("[INFO] No follows today")
        return

    to_follow = random.sample(users, num_to_follow)

    for username in to_follow:
        try:
            await page.goto(f"https://x.com/{username}")
            await page.wait_for_timeout(random.randint(3000, 5450))

            follow_button = page.get_by_role("button", name="Follow")
            if await follow_button.count() > 0:
                await follow_button.first.click()
                await page.wait_for_timeout(random.randint(6700, 15349))
                print(f"[INFO] Followed @{username} ✅")
            else:
                print(f"[INFO] Already following @{username} or button not found")
        except Exception as e:
            print(f"[WARN] Could not follow @{username}: {e}")

    await page.goto(home_url)
    await human_delay(2.32, 3.94)
