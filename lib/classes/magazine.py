from typing import List
from classes.author import Author
from classes.article import Article

class Magazine:
    def __init__(self, name: str, category: str):
        self._name = name
        self._category = category
        self._articles: List[Article] = []

    
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, new_name):
        if isinstance(new_name, str) and 2 <= len(new_name) <= 16:
            self._name = new_name

    
    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, new_category):
        if isinstance(new_category, str) and len(new_category) > 0:
            self._category = new_category

    
    def articles(self) -> List[Article]:
        return self._articles.copy() if self._articles else None

    
    def article_titles(self) -> List[str]:
        if not self._articles:
            return None
        return [article.title for article in self._articles]

    
    def contributing_authors(self) -> List[Author]:
        if not self._articles:
            return None
        author_count = {}
        for article in self._articles:
            author_count[article.author] = author_count.get(article.author, 0) + 1
        return [author for author, count in author_count.items() if count > 2]
