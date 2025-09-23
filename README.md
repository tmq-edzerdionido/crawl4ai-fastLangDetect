# Crawl4AI x Fast-LangDetect

## What is Crawl4AI?
It's an AI-ready web crawling tailored for large language models, AI agents, and data pipelines. Fully open source, flexible, and built for real-time performance, **Crawl4AI** empowers developers with unmatched speed, precision, and deployment ease.

## What is Fast-LangDetect?
It's an ultra-fast and highly accurate language detection library based on FastText, a library developed by Facebook. Its incredible speed and accuracy make it 80x faster than conventional methods and deliver up to 95% accuracy.

## What does this library do?
This library leverages both **Crawl4AI** and **Fast-LangDetect** to detect a website’s language from crawled content.

### Check out the packages mentioned:
https://pypi.org/project/fast-langdetect/  
https://docs.crawl4ai.com/

## Installation
```bash
pip install -r requirements.txt
```

## Usage
NOTE: Crawl4AI uses a simple crawl that returns page markdown (see the docs above).

### Basic Usage
```python
import asyncio
from crawler import CrawlerService, ErrorResult, SimpleDetectionResult

async def main():
    detector = CrawlerService()

    result = await detector.simple_langdetect("https://example.com")
    if isinstance(result, ErrorResult):
        print("Error:", result.error_message)
    else:
        assert isinstance(result, SimpleDetectionResult)
        print("Language:", result.detected_language)
        print("Content:", result.content_excerpt)

asyncio.run(main())
```

### Advanced Usage with Model Selection
```python
import asyncio
from crawler import CrawlerService, ErrorResult, AdvancedDetectionResult

async def main():
    detector = CrawlerService()
    result = await detector.langdetect_from_url(
        "https://fr.wikipedia.org",
        model="full",
        k=1
    )
    if isinstance(result, ErrorResult):
        print("Error:", result.error_message)
    else:
        assert isinstance(result, AdvancedDetectionResult)
        # List[LangScore] -> e.g. [LangScore(lang='fr', score=0.97)]
        print("Predictions:", result.detected_language)
        print("Content:", result.content_excerpt)

asyncio.run(main())
```

### Batch Processing Multiple URLs
```python
import asyncio
from crawler import CrawlerService, ErrorResult, SimpleDetectionResult

async def detect_multiple_sites():
    detector = CrawlerService()
    urls = [
        "https://example.com",
        "https://fr.wikipedia.org",
        "https://de.wikipedia.org",
        "https://es.wikipedia.org"
    ]
    for url in urls:
        result = await detector.simple_langdetect(url)
        if isinstance(result, ErrorResult):
            print(f"{url} -> error: {result.error_message}")
        else:
            assert isinstance(result, SimpleDetectionResult)
            print(f"{url} -> {result.detected_language}")

asyncio.run(detect_multiple_sites())
```

## API Reference

### CrawlerService Class
Main service class for crawling and language detection.

#### `simple_langdetect(url: str) -> SimpleDetectionResult | ErrorResult`
- Returns:
  - `SimpleDetectionResult(url, detected_language: str, content_excerpt: str)` on success
  - `ErrorResult(url, detected_language="error", error_message: str)` on crawl failure
- Example:
```python
res = await detector.simple_langdetect("https://example.com")
if not isinstance(res, ErrorResult):
    print(res.url, res.detected_language)
```

#### `langdetect_from_url(url: str, model: Literal["auto","full","lite"]="auto", k: int=1) -> AdvancedDetectionResult | ErrorResult`
- Returns:
  - `AdvancedDetectionResult(url, detected_language: List[LangScore], content_excerpt: str)`
    - `LangScore` has fields `lang: str`, `score: float`
  - `ErrorResult(...)` on crawl failure
- Example:
```python
res = await detector.langdetect_from_url("https://fr.wikipedia.org", model="full", k=1)
if not isinstance(res, ErrorResult):
    # e.g., [LangScore(lang='fr', score=0.97)]
    print(res.detected_language)
```

### Notes on Pydantic Models
- Fields are accessed via dot notation (e.g., `res.url`, not `res["url"]`).
- To convert a model to a dict/JSON:
  - Pydantic v2: `res.model_dump()` / `res.model_dump_json()`
  - Pydantic v1: `res.dict()` / `res.json()`

## Model Selection

| Model | Accuracy | Speed | Memory Usage | Use Case |
|------|----------|-------|--------------|---------|
| `auto` | High | Fast | Medium | Recommended default |
| `full` | Highest | Slower | High | Max accuracy |
| `lite` | Good | Fastest | Low | Throughput-critical |

## Error Handling
```python
from crawler import ErrorResult

res = await detector.simple_langdetect("https://invalid-url.com")
if isinstance(res, ErrorResult):
    print("Error:", res.error_message)
```

## Testing
```bash
python test.py
# or with pytest (if added)
pytest -q
```

## Requirements
- Python 3.8+
- crawl4ai
- fast-langdetect

## License
MIT License - see LICENSE file for details.