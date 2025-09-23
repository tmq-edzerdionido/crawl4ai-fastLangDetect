from crawl4ai import AsyncWebCrawler
from fast_langdetect import detect, detect_language, LangDetector, LangDetectConfig
from typing import List, Literal, Union
from pydantic import BaseModel, AnyUrl

class LangScore(BaseModel):
  lang: str
  score: float

class SimpleDetectionResult(BaseModel):
  url: AnyUrl
  detected_language: str                 # "en", "unknown"
  content_excerpt: str

class AdvancedDetectionResult(BaseModel):
  url: AnyUrl
  detected_language: List[LangScore]     # top-k with scores
  content_excerpt: str

class ErrorResult(BaseModel):
  url: AnyUrl
  detected_language: Literal["error"]
  error_message: str

class CrawlerService:
  def __init__(self):
    self.crawler = AsyncWebCrawler()
    self.lang_config = LangDetectConfig(max_input_length=500)
    self.lang_detector = LangDetector(self.lang_config)
    
  async def simple_langdetect(self, url: str) -> Union[SimpleDetectionResult, ErrorResult]:
    async with self.crawler as crawler:
      result = await crawler.arun(url)
      if result.success and result.markdown:
        content = result.markdown
        try:
          lang = detect_language(content)  # str
        except Exception:
          lang = "unknown"
        return SimpleDetectionResult(
          url=url,
          detected_language=lang,
          content_excerpt=content[:200]
        )
      else:
        return ErrorResult(
          url=url,
          detected_language="error",
          error_message=getattr(result, "error_message", "Unknown error")
        )

  async def langdetect_from_url(
    self,
    url: str,
    model: Literal["auto", "full", "lite"] = "auto",
    k: int = 1
  ) -> Union[AdvancedDetectionResult, ErrorResult]:
    async with self.crawler as crawler:
      result = await crawler.arun(url)
      if result.success and result.markdown:
        content = result.markdown
        try:
          # Expect list[dict] like [{'lang': 'en', 'score': 0.77}, ...]
          preds = self.lang_detector.detect(content, model=model, k=k)
          scores = [LangScore(lang=p["lang"], score=float(p["score"])) for p in preds]
        except Exception:
          scores = []
        return AdvancedDetectionResult(
          url=url,
          detected_language=scores,
          content_excerpt=content[:500]
        )
      else:
        return ErrorResult(
          url=url,
          detected_language="error",
          error_message=getattr(result, "error_message", "Unknown error")
        )