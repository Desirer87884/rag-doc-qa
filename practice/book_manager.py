class BookManager:
    def __init__(self):
        self.book = {}

    def add(self, book):
        ##if self.book[book.title] == book:
        if book.title in self.book:
            return False
        else:
            self.book[book.title] = book
            return True

    def remove(self, title):
        ##if self.book[title] == None:
        if title not in self.book:
            return False
        del self.book[title]
        return True

    def update(self, title, year=None, author=None):
        if title not in self.book:
            return False
        else:
            if year != None:
                self.book[title].year = year
            if author != None:
                self.book[title].author = author
            return True

    def get(self, title):
        ##return self.book[title]
        return self.book.get(title)


##不能直接返回self.book[title],self.book[title] 查不到时抛 KeyError，这条就从「断言失败」变成「程序崩


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


m = BookManager()
assert m.add(Book("三体", "刘慈欣", 2008)) is True
assert m.add(Book("三体", "刘慈欣", 2008)) is False  # 重名，不许覆盖
assert m.get("三体").year == 2008
assert m.update("三体", year=2010) is True
assert m.get("三体").year == 2010
assert m.get("三体").author == "刘慈欣"  # 没传 author，不许被改成 None
assert m.remove("三体") is True
assert m.get("三体") is None
assert m.update("没这本书", year=1) is False
print("9 个 assert 全绿")  # 期望就打印这一行
