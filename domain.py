# magazine_domain.py
class Author:
    _all_authors = []

    def __init__(self, name):
        self._name = None
        self.name = name
        self._articles = []
        Author._all_authors.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise ValueError("Name must be a string")
        if len(value) <= 0:
            raise ValueError("Name must be longer than 0 characters")
        if hasattr(self, '_name') and self._name is not None:
            raise AttributeError("Name cannot be changed after instantiation")
        self._name = value

    def articles(self):
        return self._articles

    def magazines(self):
        return list(set(article.magazine for article in self._articles))

    def add_article(self, magazine, title):
        article = Article(self, magazine, title)
        return article

    def topic_areas(self):
        if not self._articles:
            return None
        return list(set(article.magazine.category for article in self._articles))

    @classmethod
    def all(cls):
        return cls._all_authors


class Magazine:
    _all_magazines = []

    def __init__(self, name, category):
        self._name = None
        self._category = None
        self.name = name
        self.category = category
        self._articles = []
        Magazine._all_magazines.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise ValueError("Name must be a string")
        if len(value) < 2 or len(value) > 16:
            raise ValueError("Name must be between 2 and 16 characters")
        self._name = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if not isinstance(value, str):
            raise ValueError("Category must be a string")
        if len(value) <= 0:
            raise ValueError("Category must be longer than 0 characters")
        self._category = value

    def articles(self):
        return self._articles

    def contributors(self):
        return list(set(article.author for article in self._articles))

    def article_titles(self):
        if not self._articles:
            return None
        return [article.title for article in self._articles]

    def contributing_authors(self):
        author_counts = {}
        for article in self._articles:
            author = article.author
            author_counts[author] = author_counts.get(author, 0) + 1
        
        contributing_authors = [author for author, count in author_counts.items() if count > 2]
        return contributing_authors if contributing_authors else None

    @classmethod
    def top_publisher(cls):
        if not cls._all_magazines:
            return None
        
        magazines_with_articles = [mag for mag in cls._all_magazines if mag.articles()]
        if not magazines_with_articles:
            return None
            
        return max(magazines_with_articles, key=lambda mag: len(mag.articles()))

    @classmethod
    def all(cls):
        return cls._all_magazines


class Article:
    _all_articles = []

    def __init__(self, author, magazine, title):
        self._title = None
        self._author = None
        self._magazine = None
        
        self.title = title
        self.author = author
        self.magazine = magazine
        
        author._articles.append(self)
        magazine._articles.append(self)
        Article._all_articles.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str):
            raise ValueError("Title must be a string")
        if len(value) < 5 or len(value) > 50:
            raise ValueError("Title must be between 5 and 50 characters")
        if hasattr(self, '_title') and self._title is not None:
            raise AttributeError("Title cannot be changed after instantiation")
        self._title = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        # Use duck typing to avoid circular imports
        if not hasattr(value, 'name') or not isinstance(value.name, str):
            raise ValueError("Author must be an Author instance")
        self._author = value

    @property
    def magazine(self):
        return self._magazine

    @magazine.setter
    def magazine(self, value):
        # Use duck typing to avoid circular imports
        if not hasattr(value, 'name') or not isinstance(value.name, str):
            raise ValueError("Magazine must be a Magazine instance")
        self._magazine = value

    @classmethod
    def all(cls):
        return cls._all_articles


# Test the implementation
if __name__ == "__main__":
    # Create authors
    author1 = Author("John Doe")
    author2 = Author("Jane Smith")
    author3 = Author("Bob Johnson")

    # Create magazines
    magazine1 = Magazine("Tech Weekly", "Technology")
    magazine2 = Magazine("Science Today", "Science")
    magazine3 = Magazine("Health Digest", "Health")

    # Add articles
    article1 = Article(author1, magazine1, "The Future of Artificial Intelligence")
    article2 = Article(author1, magazine2, "Quantum Computing Breakthroughs")
    article3 = Article(author2, magazine1, "Python Programming Best Practices")
    article4 = Article(author2, magazine1, "Web Development Trends 2024")
    article5 = Article(author2, magazine1, "Mobile App Design Patterns")
    article6 = Article(author3, magazine3, "Healthy Eating Habits for Programmers")

    # Test functionality
    print("=== Author Tests ===")
    print(f"Author1 articles: {len(author1.articles())}")
    print(f"Author1 magazines: {[mag.name for mag in author1.magazines()]}")
    print(f"Author1 topic areas: {author1.topic_areas()}")

    print("\n=== Magazine Tests ===")
    print(f"Magazine1 articles: {len(magazine1.articles())}")
    print(f"Magazine1 contributors: {[author.name for author in magazine1.contributors()]}")
    print(f"Magazine1 article titles: {magazine1.article_titles()}")
    print(f"Magazine1 contributing authors: {[author.name for author in magazine1.contributing_authors()] if magazine1.contributing_authors() else None}")

    print("\n=== Article Tests ===")
    print(f"Article1 title: {article1.title}")
    print(f"Article1 author: {article1.author.name}")
    print(f"Article1 magazine: {article1.magazine.name}")

    print("\n=== Top Publisher ===")
    top_mag = Magazine.top_publisher()
    print(f"Top publisher: {top_mag.name if top_mag else 'None'}")

    # Test validation
    print("\n=== Validation Tests ===")
    try:
        invalid_author = Author("")
    except ValueError as e:
        print(f"Author validation: {e}")

    try:
        magazine1.name = "A"  # Too short
    except ValueError as e:
        print(f"Magazine name validation: {e}")

    print("\nAll tests completed!")