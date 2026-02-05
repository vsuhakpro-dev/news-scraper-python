"""
News Scraper - Web Scraping Demo Project
=========================================
A simple Python web scraper that fetches news articles from a public API
and saves them to JSON and CSV formats.

Author: Portfolio Demo
Purpose: Demonstrate web scraping and data processing skills
"""

import requests
import json
import csv
from datetime import datetime
import os


class NewsScraper:
    """
    A web scraper for fetching and processing news articles.
    """
    
    def __init__(self, category='technology', max_results=20):
        """
        Initialize the news scraper.
        
        Args:
            category (str): News category to fetch
            max_results (int): Maximum number of articles to retrieve
        """
        self.category = category
        self.max_results = max_results
        self.base_url = "https://newsapi.org/v2/top-headlines"
        # Using demo API - in production, use your own API key
        self.api_key = "demo"
        
    def fetch_news(self):
        """
        Fetch news articles from the API.
        
        Returns:
            list: List of article dictionaries
        """
        print(f"Fetching {self.category} news...")
        
        params = {
            'category': self.category,
            'pageSize': self.max_results,
            'apiKey': self.api_key
        }
        
        try:
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            articles = data.get('articles', [])
            print(f"✓ Successfully fetched {len(articles)} articles")
            return articles
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Error fetching news: {e}")
            return []
    
    def clean_article(self, article):
        """
        Clean and structure article data.
        
        Args:
            article (dict): Raw article data
            
        Returns:
            dict: Cleaned article data
        """
        return {
            'title': article.get('title', 'N/A'),
            'source': article.get('source', {}).get('name', 'Unknown'),
            'author': article.get('author', 'Unknown'),
            'description': article.get('description', 'N/A'),
            'url': article.get('url', ''),
            'published_at': article.get('publishedAt', ''),
            'scraped_at': datetime.now().isoformat()
        }
    
    def save_to_json(self, articles, filename=None):
        """
        Save articles to JSON file.
        
        Args:
            articles (list): List of articles
            filename (str): Output filename
        """
        if filename is None:
            filename = f'news_{self.category}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        
        output_dir = 'output'
        os.makedirs(output_dir, exist_ok=True)
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(articles, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Saved to {filepath}")
        return filepath
    
    def save_to_csv(self, articles, filename=None):
        """
        Save articles to CSV file.
        
        Args:
            articles (list): List of articles
            filename (str): Output filename
        """
        if not articles:
            print("✗ No articles to save")
            return
        
        if filename is None:
            filename = f'news_{self.category}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        
        output_dir = 'output'
        os.makedirs(output_dir, exist_ok=True)
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=articles[0].keys())
            writer.writeheader()
            writer.writerows(articles)
        
        print(f"✓ Saved to {filepath}")
        return filepath
    
    def run(self):
        """
        Main execution method - fetch and save news.
        """
        print("\n" + "="*50)
        print("NEWS SCRAPER")
        print("="*50 + "\n")
        
        # Fetch articles
        raw_articles = self.fetch_news()
        
        if not raw_articles:
            print("\n✗ No articles fetched. Exiting.")
            return
        
        # Clean articles
        print("\nCleaning article data...")
        cleaned_articles = [self.clean_article(article) for article in raw_articles]
        print(f"✓ Processed {len(cleaned_articles)} articles")
        
        # Save to files
        print("\nSaving data...")
        self.save_to_json(cleaned_articles)
        self.save_to_csv(cleaned_articles)
        
        print("\n" + "="*50)
        print("SCRAPING COMPLETE!")
        print("="*50 + "\n")
        
        return cleaned_articles


def main():
    """
    Example usage of the NewsScraper class.
    """
    # Example 1: Technology news
    scraper = NewsScraper(category='technology', max_results=20)
    scraper.run()
    
    # Example 2: Business news (uncomment to use)
    # scraper = NewsScraper(category='business', max_results=15)
    # scraper.run()


if __name__ == "__main__":
    main()
