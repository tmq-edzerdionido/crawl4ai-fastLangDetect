from crawl4ai import AsyncWebCrawler
from fast_langdetect import detect, detect_language, LangDetector, LangDetectConfig

class CrawlerService:
  def __init__(self):
    self.crawler = AsyncWebCrawler()
    self.lang_config = LangDetectConfig(max_input_length=500)
    self.lang_detector = LangDetector(self.lang_config)
    
  async def simple_langdetect(self, url):
    async with self.crawler as crawler:
      result = await crawler.arun(url)      
      if result.success and result.markdown:
        content = result.markdown
        try:
          lang = detect_language(content)
        except Exception:
          lang = "unknown"
        return {
          "url": url,
          "detected_language": lang,
          "content_excerpt": content[:200]
        }
      else: 
        return {
          "url": url,
          "detected_language": "error",
          "error_message": getattr(result, "error_message", "Unknown error")
        }
  
  async def langdetect_from_url(self, url, model="auto", k=1):
    async with self.crawler as crawler:
      result = await crawler.arun(url)      
      if result.success:
        content = result.markdown
        try:
          
          lang = self.lang_detector.detect(content, model=model, k=k)
        except Exception:
          lang = "unknown"
        return {
          "url": url,
          "detected_language": lang,
          "content_excerpt": result.markdown[:500],
        }
      else: 
        return {
          "url": url,
          "detected_language": "error",
          "error_message": getattr(result, "error_message", "Unknown error")
        }