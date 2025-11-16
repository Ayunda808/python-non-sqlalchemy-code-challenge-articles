from classes.author import Author
from classes.magazine import Magazine

class Article:
    def __init__(self, author: Author, magazine: Magazine, title: str):
        self._title = title
        self.author = author       
        self.magazine = magazine   

        
        author._articles.append(self)
        magazine._articles.append(self)

    @property
    def title(self):
        return self._title
