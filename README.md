# Twitter Automation Bot

This project is a Twitter automation script for warming up and managing multiple accounts.  
It is built using the **Playwright** framework and works with **AdsPower browser profiles**.

## Features

- Automatic posting from predefined posts per account
- Randomized scrolling to simulate human behavior
- Automatic likes on posts from the feed
- Random subscriptions/follows from a user list
- Human-like typing with typos and corrections
- Actions executed in randomized order for more natural behavior

## Requirements

- Python 3.11+
- Playwright (`pip install playwright`)
- HTTPX (`pip install httpx`)
- AdsPower browser profiles set up locally

## Setup

1. Clone the repository:

```bash
git clone https://github.com/yourusername/twitter-automation.git
cd twitter-automation
```

2. Install dependencies:

```bash
pip install -r requirements.txt
playwright install
```

3. Prepare AdsPower profiles locally and make sure the API is running.
Replace the placeholder in main.py:

```Bash
LOCAL_API_BASE = "Your_ADS_Browser_API"
```
with your local AdsPower API URL (usually something like http://127.0.0.1:50325).
4. Create accounts JSON file (accs_2.json) with your account IDs and names:

```bash
{
  "profiles": [
    {"id": "profile_id_1", "name": "account1"},
    {"id": "profile_id_2", "name": "account2"}
  ]
}
```

5. Prepare posts for each account in data/posts_x/{profile_name}.json:

```bash
{
  "posts": [
    {"text": "Hello world!", "posted": false},
    {"text": "Another tweet", "posted": false}
  ]
}
```

6. Prepare a list of users to follow in data/for_suscribe.txt:
```
user1
user2
user3
```
Each line is a username to follow.

### Usage

Run the main script:

```bash
python main.py
```

#### The script will:

1. Launch AdsPower profiles one by one

2. Check if the user is logged in

3. Perform a randomized set of actions:

4. Publish posts

5. Scroll feed

6. Like posts

7. Follow users

8. Close the profile and wait for a random delay before the next account

### Notes

Human-like delays and randomized behavior are included to reduce detection risks.

You can adjust the number of posts, likes, follows, and scrolls in main.py by modifying the respective function parameters.

Make sure your AdsPower browser profiles are logged in to the correct Twitter accounts.

Randomized actions ensure that the order of posting, liking, scrolling, and following is different each run.

### Folder struction

```
twitter-automation/
│
├─ main.py                 # Main script
├─ utils.py                # Human-like typing and delays
├─ twitter_activ.py        # Twitter actions (post, likes, scroll, follow)
├─ accs_2.json             # List of accounts
├─ data/
│   ├─ posts_x/
│   │   ├─ account1.json   # Posts for account1
│   │   └─ account2.json   # Posts for account2
│   └─ for_suscribe.txt    # List of users to follow
└─ README.md
```

