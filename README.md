# Async News Fetcher

A Python project that fetches headlines from 5 news sources concurrently using asyncio.

## What it does
- Fetches headlines from BBC, Reuters, CNN, Al Jazeera and AP News simultaneously
- Uses asyncio and gather() to run all requests concurrently
- Completes in ~2 seconds instead of 6 seconds sequentially

## What I learned
- Asyncio and async/await
- How the Python event loop works
- Concurrent tasks with asyncio.gather()
- The difference between await and create_task()

## How to run it
1. Clone this repo
2. Install dependencies: pip install -r requirements.txt
3. Run: python news_fetcher.py

## Author
Kidus — learning AI development in public
Week 1 of 16-week AI developer roadmap