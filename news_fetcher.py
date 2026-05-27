import asyncio
import random

NEWS_SOURCES = {
    "BBC":        1.5,
    "Reuters":    0.8,
    "CNN":        2.1,
    "Al Jazeera": 1.2,
    "AP News":    0.5,
}

HEADLINES = [
    "Tech stocks rise after AI announcement",
    "Scientists discover new species in deep ocean",
    "Global climate summit reaches new agreement",
    "Sports team wins championship after 20 years",
    "New Python version released with major features",
]

async def fetch_headlines(source, delay):
    print(f"  Fetching from {source}...")
    await asyncio.sleep(delay)
    headline = random.choice(HEADLINES)
    print(f"  Got response from {source}")
    return {"source": source, "headline": headline}

async def fetch_all_news():
    print("Starting news fetch...\n")
    tasks = [
        fetch_headlines(source, delay)
        for source, delay in NEWS_SOURCES.items()
    ]
    results = await asyncio.gather(*tasks)
    print("\n--- Today's Headlines ---")
    for result in results:
        print(f"[{result['source']}] {result['headline']}")

asyncio.run(fetch_all_news())