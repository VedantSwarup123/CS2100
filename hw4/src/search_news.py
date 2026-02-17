import requests
from typing import Optional, List, Dict, Any
import sys
from src.article import Article
import os
sys.path.append(".")
#add src back to imports so paw to grader works (esp if error test without explanation)


class SearchNews:
    """
    Class to interact with the News API and retrieve news articles.
    """

    def __init__(self, api_key: str):
        """
        Initialize SearchNews by reading API key from file.

        Args:
            api_key_file: Path to file containing the API key
        """
        with open(api_key,"r") as file_object:
            self.api_key = file_object.read().strip()
        if not self.api_key:
            raise ValueError("API key file was empty.")
    

    def get_top_headlines(self, *terms: str) -> List[Article]:
        """
        Get top headlines from the News API.

        Args:
            date: Optional date filter (YYYY-MM-DD format)
            domain: Optional domain filter (e.g., 'bbc.co.uk')
            language: Optional language filter (e.g., 'en')
            *terms: Variable number of search terms

        Returns:
            List of Article objects
        """
        
        params = {
            "apiKey": self.api_key,
            "country": "us"  
        }

        
        if terms:
            params["q"] = " ".join(terms)

        
        response = self._make_request("top-headlines", params)


        return self._create_articles_from_response(response)






    def get_everything(
        self,
        date: Optional[str] = None,
        domains: Optional[List[str]] = None,
        language: Optional[str] = None,
        *terms: str
    ) -> List[Article]:
        """
        Get everything from the News API.

        Args:
            date: Optional date filter (YYYY-MM-DD format)
            domain: Optional domain filter (e.g., 'bbc.co.uk')
            language: Optional language filter (e.g., 'en')
            *terms: Variable number of search terms

        Returns:
            List of Article objects
        """
        # Build parameters for the API request
        params = {
            "apiKey": self.api_key,
            "q": " ".join(terms)
        }

        # Add optional parameters if provided
        if date:
            params["from"] = date
        if domains:
            params["domains"] = ",".join(domains)
        if language:
            params["language"] = language

        # Make the API request
        response = self._make_request("everything", params)

        # Parse response and create Article objects
        return self._create_articles_from_response(response)

    def _make_request(self, endpoint: str, params: Dict[str, str]) -> Any:
        """
        Helper method to make API requests.

        Args:
            endpoint: API endpoint (e.g., 'top-headlines')
            params: Query parameters for the request

        Returns:
            Dictionary of JSON response
        """
        base_url = f"https://newsapi.org/v2/{endpoint}"
        response = requests.get(base_url, params=params)
        response.raise_for_status()  # Raise exception for bad status codes
        return response.json()

    def _create_articles_from_response(self, response_data: Dict[str, Any]) -> List[Article]:
        """
        Helper method to create Article objects from API response.

        Args:
            response_data: JSON response from API

        Returns:
            List of Article objects
        """
        articles: List[Article] = []
        article_data = response_data.get("articles", [])
        for a in article_data:
            # Extract source name from source object
            source_name = (a.get("source", {}).get("name")
                          if isinstance(a.get("source"), dict)
                          else a.get("source"))

            article = Article(
                url=a.get("url"),
                source=source_name,
                author=a.get("author"),
                title=a.get("title"),
                description=a.get("description"),
                published_at=a.get("publishedAt"),
                content=a.get("content")
            )
            articles.append(article)

        return articles

