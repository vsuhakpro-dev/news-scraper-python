# 📰 News Scraper

A Python web scraper that fetches news articles from NewsAPI and exports them to JSON and CSV formats.

## 🎯 Purpose

This project demonstrates:
- Web scraping using REST APIs
- Data extraction and cleaning
- JSON and CSV data export
- Error handling and logging
- Object-oriented Python programming

## ✨ Features

- Fetch news articles by category (technology, business, sports, etc.)
- Clean and structure article data
- Export to both JSON and CSV formats
- Timestamp tracking for data freshness
- Organized output directory structure

## 🛠️ Technologies Used

- **Python 3.8+**
- **requests** - HTTP library for API calls
- **json** - JSON data handling
- **csv** - CSV file operations

## 📦 Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/news-scraper.git
cd news-scraper
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Basic Usage

Run the scraper with default settings (technology news):
```bash
python main.py
```

### Custom Usage

```python
from main import NewsScraper

# Fetch business news
scraper = NewsScraper(category='business', max_results=15)
scraper.run()

# Fetch sports news
scraper = NewsScraper(category='sports', max_results=10)
articles = scraper.run()
```

### Available Categories

- `technology`
- `business`
- `sports`
- `entertainment`
- `health`
- `science`

## 📁 Output

Results are saved in the `output/` directory:

```
output/
├── news_technology_20260205_143022.json
└── news_technology_20260205_143022.csv
```

### JSON Format
```json
[
  {
    "title": "Article Title",
    "source": "TechCrunch",
    "author": "John Doe",
    "description": "Article description...",
    "url": "https://example.com/article",
    "published_at": "2026-02-05T10:30:00Z",
    "scraped_at": "2026-02-05T14:30:22.123456"
  }
]
```

### CSV Format
Clean tabular format with all article fields.

## 🔧 Configuration

Modify parameters in `main.py`:
- `category`: News category to fetch
- `max_results`: Number of articles (1-100)

## 📝 Use Cases

- **Content Curation**: Aggregate news for newsletters or blogs
- **Market Research**: Track industry news and trends
- **Data Analysis**: Collect data for sentiment analysis or NLP projects
- **News Monitoring**: Automated daily news digests

## ⚠️ Note

This demo uses a public API endpoint. For production use:
1. Register at [NewsAPI.org](https://newsapi.org)
2. Get your free API key
3. Replace `self.api_key = "demo"` with your actual key

## 📄 License

MIT License - Free to use for portfolio and learning purposes.

## 👤 Author

Portfolio demonstration project showcasing Python web scraping skills.

---

**Built with Python 🐍 | Part of Python Automation Portfolio**
