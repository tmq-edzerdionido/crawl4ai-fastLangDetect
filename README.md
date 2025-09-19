# Crawl4AI x Fast-LangDetect

## What is Crawl4AI?
It's an AI-ready web crawling tailored for large language models, AI agents, and data pipelines. Fully open source, flexible, and built for real-time performance, **Crawl4AI** empowers developers with unmatched speed, precision, and deployment ease.

## What is Fast-LangDetect?
It's an ultra-fast and highly accurate language detection library based on FastText, a library developed by Facebook. Its incredible speed and accuracy make it 80x faster than conventional methods and deliver up to 95% accuracy.

## What does this library do?
This library leverages both **Crawl4AI** and **Fast-LangDetect packages**. And the usage of this is to detect what language a website has.

### Check out the packages mentioned:
https://pypi.org/project/fast-langdetect/
https://docs.crawl4ai.com/

## Installation
```bash
pip install -r requirements.txt
```

## Usage
**NOTE: The Crawl4AI right now uses a simple crawl run explained [here](https://docs.crawl4ai.com/). And it returns a markdown of the website we're crawling.**

### Basic Usage

```python
import asyncio
from crawler import CrawlerService

async def main():
    detector = CrawlerService()
    
    # Simple language detection
    result = await detector.simple_langdetect("https://example.com")
    print(f"Language: {result['detected_language']}")
    print(f"Content: {result['content_excerpt']}")

asyncio.run(main())
```

### Advanced Usage with Model Selection

```python
import asyncio
from crawler import CrawlerService

async def main():
    detector = CrawlerService()
    
    # Advanced detection with confidence scoring
    result = await detector.langdetect_from_url(
        "https://fr.wikipedia.org", 
        model="full", 
        k=1
    )
    print(f"Language: {result['detected_language']}")
    print(f"Content: {result['content_excerpt']}")

asyncio.run(main())
```

### Batch Processing Multiple URLs

```python
import asyncio
from crawler import CrawlerService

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
        print(f"{url} -> {result['detected_language']}")

asyncio.run(detect_multiple_sites())
```

## API Reference

### CrawlerService Class

The main service class for language detection.

#### Methods

##### `simple_langdetect(url: str) -> dict`

Performs basic language detection on a website using the fast-langdetect library.

**Parameters:**
- `url` (str): The URL to analyze

**Returns:**
```python
{
    "url": "https://example.com",
    "detected_language": "en",
    "content_excerpt": "Hello World..."
}
```

**Example:**
```python
detector = CrawlerService()
result = await detector.simple_langdetect("https://example.com")
print(result['detected_language'])  # Output: "en"
```

##### `langdetect_from_url(url: str, model: str = "auto", k: int = 1) -> dict`

Advanced language detection with model selection and confidence scoring.

**Parameters:**
- `url` (str): The URL to analyze
- `model` (str, optional): Detection model ("auto", "full", "lite")
- `k` (int, optional): Number of top predictions to return (default: 1)

**Returns:**
```python
{
    "url": "https://example.com",
    "detected_language": [{'lang': 'en', 'score': 0.7722454071044922}],
    "content_excerpt": "Hello World..."
}
```

**Example:**
```python
detector = CrawlerService()
result = await detector.langdetect_from_url(
    "https://fr.wikipedia.org", 
    model="full"
)
print(result['detected_language'])  # Output: "fr"
```

## Model Selection

| Model | Accuracy | Speed | Memory Usage | Use Case |
|-------|----------|-------|--------------|----------|
| `auto` | High | Fast | Medium | **Recommended** - Balances accuracy and performance |
| `full` | Highest | Slower | High | Maximum accuracy needed |
| `lite` | Good | Fastest | Low | Speed-critical applications |

## Error Handling

The library gracefully handles various error conditions:

```python
result = await detector.simple_langdetect("https://invalid-url.com")

if result['detected_language'] == 'error':
    print(f"Error: {result.get('error_message', 'Unknown error')}")
elif result['detected_language'] == 'unknown':
    print("Could not determine language")
else:
    print(f"Detected language: {result['detected_language']}")
```

## Testing

Run the included test suite:

```bash
python test.py
```

## Performance

- **Detection Speed**: 80x faster than conventional methods
- **Accuracy**: Up to 95% with FastText models
- **Supported Languages**: 100+ languages
- **Memory Usage**: Optimized for production use

## Requirements

- Python 3.8+
- crawl4ai
- fast-langdetect

## License

MIT License - see LICENSE file for details.