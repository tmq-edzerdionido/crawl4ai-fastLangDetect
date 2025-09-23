# /home/edsaur/asg-platform/crawl4ai-lang/test_run.py
import asyncio
from crawler import CrawlerService, ErrorResult, AdvancedDetectionResult, SimpleDetectionResult

async def main():
  svc = CrawlerService()

  # 1) Simple detection
  r1 = await svc.simple_langdetect("https://example.com")
  if isinstance(r1, ErrorResult):
    print("simple_langdetect error:", r1.error_message)
  else:
    assert isinstance(r1, SimpleDetectionResult)
    print("simple_langdetect:", r1.detected_language, r1.content_excerpt[:60])

  # 2) Advanced detection (top‑k with scores)
  r2 = await svc.langdetect_from_url("https://fr.wikipedia.org", model="full", k=1)
  if isinstance(r2, ErrorResult):
    print("langdetect_from_url error:", r2.error_message)
  else:
    assert isinstance(r2, AdvancedDetectionResult)
    print("langdetect_from_url:", r2.detected_language)

  # 3) Error path (bad URL)
  r3 = await svc.simple_langdetect("https://this-domain-should-not-exist.tld")
  print("bad url ->", type(r3).__name__, getattr(r3, "error_message", None))

asyncio.run(main())