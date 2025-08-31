import asyncio
import random

async def human_delay(min_sec=1.36, max_sec=3.99):
    """Random human-like delay between actions"""
    delay = random.uniform(min_sec, max_sec)
    await asyncio.sleep(delay)


# async def human_type(locator, text: str, min_delay=40, max_delay=430):
#     """Type text character by character with random delays"""
#     for ch in text:
#         await locator.type(ch, delay=random.uniform(min_delay, max_delay))


# 👇 Enhanced typing with typos simulation
async def human_type(element, text: str, min_delay=0.05, max_delay=0.18, typo_chance=0.08):
    """Type text with simulated mistakes, pauses, and corrections"""
    for i, char in enumerate(text):
        # Dynamic typo probability (higher at the start, lower at the end)
        dynamic_typo_chance = typo_chance * (1 - i / len(text))

        # Chance to make a typo
        if random.random() < dynamic_typo_chance:
            wrong_char = random.choice("abcdefghijklmnopqrstuvwxyz")
            await element.type(wrong_char)
            await asyncio.sleep(random.uniform(0.05, 0.2))
            await element.press("Backspace")
            await asyncio.sleep(random.uniform(0.05, 0.25))

        # Type the correct character
        await element.type(char)

        # Simulate pauses between words or punctuation
        if char in [".", ",", "!", "?", ";", ":"]:
            await asyncio.sleep(random.uniform(0.25, 0.55))
        elif char == " ":
            await asyncio.sleep(random.uniform(0.15, 0.35))
        else:
            await asyncio.sleep(random.uniform(min_delay, max_delay))
