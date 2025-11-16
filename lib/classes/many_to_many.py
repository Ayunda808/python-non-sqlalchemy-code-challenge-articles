class Author:
    all = []

    def __init__(self, name):
        self._name = name
        self._articles = []
        Author.all.append(self)

    @property
    def name(self):
        return self._name  

    def add_article(self, magazine, title):
        """Creates and returns a new Article linked to this author and magazine"""
        article = Article(self, magazine, title)
        return article

    def articles(self):
        """Returns a list of articles written by this author"""
        return self._articles

    def magazines(self):
        """Returns unique magazines this author has written for"""
        return list({article.magazine for article in self._articles})

    def topic_areas(self):
        """Returns unique magazine categories for this author or None if no articles"""
        if not self._articles:
            return None
        return list({article.magazine.category for article in self._articles})


class Magazine:
    all = []

    def __init__(self, name, category):
        self._name = name
        self._category = category
        self._articles = []
        Magazine.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and 2 <= len(value) <= 16:
            self._name = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if isinstance(value, str) and len(value) > 0:
            self._category = value

    def articles(self):
        """Returns list of all articles for this magazine"""
        return self._articles

    def article_titles(self):
        """Returns list of article titles or None if no articles"""
        if not self._articles:
            return None
        return [article.title for article in self._articles]

    def contributors(self):
        """Returns list of authors who have written at least one article for this magazine"""
        if not self._articles:
            return None
        return list({article.author for article in self._articles})

    def contributing_authors(self):
        """Returns authors who have written more than 2 articles for this magazine"""
        if not self._articles:
            return None
        counts = {}
        for article in self._articles:
            counts[article.author] = counts.get(article.author, 0) + 1
        return [author for author, c in counts.items() if c > 2] or None


class Article:
    all = []

    def __init__(self, author, magazine, title):
        self._title = title
        self._author = author
        self._magazine = magazine
        Article.all.append(self)

        
        if hasattr(author, "_articles"):
            author._articles.append(self)
        if hasattr(magazine, "_articles"):
            magazine._articles.append(self)

    @property
    def title(self):
        return self._title  

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, new_author):
        if isinstance(new_author, Author):
            
            if self._author and self in self._author._articles:
                self._author._articles.remove(self)
            self._author = new_author
            new_author._articles.append(self)

    @property
    def magazine(self):
        return self._magazine

    @magazine.setter
    def magazine(self, new_magazine):
        if isinstance(new_magazine, Magazine):
            
            if self._magazine and self in self._magazine._articles:
                self._magazine._articles.remove(self)
            self._magazine = new_magazine
            new_magazine._articles.append(self)
