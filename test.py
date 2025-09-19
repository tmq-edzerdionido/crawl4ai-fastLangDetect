import asyncio
from crawler import CrawlerService

async def main():
    detector = CrawlerService()
    test_urls = [
        "https://example.com",
        "https://fr.wikipedia.org",
        "https://de.wikipedia.org"
    ]

    for url in test_urls:
        # result = await detector.simple_langdetect(url)        
        result = await detector.langdetect_from_url(url, model="full", k=1)
        print(f"URL: {result['url']}")
        print(f"Detected language: {result['detected_language']}")
        print(f"Markdown: {result['content_excerpt']}...\n{'-'*40}")
    
if __name__ == "__main__":
  asyncio.run(main())