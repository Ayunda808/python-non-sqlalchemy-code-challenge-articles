from typing import List
from classes.article import Article
from classes.magazine import Magazine

class Author:
    def __init__(self, name: str):
        self._name = name
        self._articles: List[Article] = []

    @property
    def name(self):
        return self._name


    def add_article(self, magazine: Magazine, title: str) -> Article:
        article = Article(self, magazine, title)
        self._articles.append(article)
        return article

    
    def articles(self) -> List[Article]:
        return self._articles.copy()


    def magazines(self) -> List[Magazine]:
        mags = [article.magazine for article in self._articles]
        return list(dict.fromkeys(mags)) if mags else []

    
    def topic_areas(self) -> List[str]:
        topics = [article.magazine.category for article in self._articles]
        return list(dict.fromkeys(topics)) if topics else []
