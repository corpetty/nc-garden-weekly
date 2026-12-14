# NC Garden Weekly — config

LOCATION = {
    "city": "Greensboro",
    "state": "NC",
    "county": "Guilford",
    "zone": "7b",
    "zip": "27401",
    "last_frost": "April 7",
    "first_frost": "October 28",
}

REDDIT_SUBREDDITS = [
    "vegetablegardening",
    "homestead",
    "gardening",
    "NorthCarolina",
]

REDDIT_MIN_SCORE = 50
REDDIT_POST_LIMIT = 100

RELEVANCE_MIN_SCORE = 5  # out of 10

VLLM_BASE = "http://localhost:8000"
VLLM_MODEL = "qwen3.8-27b"

GITHUB_REPO = "corpetty/nc-garden-weekly"
GITHUB_BRANCH = "main"
OUTPUT_DIR = "docs"  # GitHub Pages serves from /docs on main branch
