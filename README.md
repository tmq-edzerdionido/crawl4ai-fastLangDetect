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
`pip install requirements.txt`

## Usage
**NOTE: The Crawl4AI right now uses a simple crawl run explained [here](https://docs.crawl4ai.com/). And it returns a markdown of the website we're crawling.**

Right now, we have two methods to use:

 1. `simple_detect_crawl(url)` 
This uses the `detect_language()` in fast-langdetect. The  `detect_language()`  returns the detected language.

This is the example return:
```python
{
"url": "https://www.example.com,
"detected_language": EN,
"content_excerpt": "Hello World..."
}
```
### Advanced Usage: Confidence Scoring
Use `langdetect_from_url(url, model='full', k=1)` to get more accurate results and a confidence score:
```

```

### Model Choices
- **full** – Highest accuracy, more memory.
- **auto** – Robust: falls back to lite if necessary.