##1
class Book:
    def __init__(
        self, title, author, year
    ):  ##self 代表类的实例，self 在定义类的方法时是必须有的，虽然在调用时不必传入相应的参数。
        self.title = title
        self.author = author
        self.year = year

    '''def __repr__(self):
        title = str(self.title)
        author =str(self.author)
        year=str(self.year)
        return "Book('"+title+"',"+"'"+author+"',"+year+")"'''

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.year})"


b = Book("三体", "刘慈欣", 2008)
print(b)  # 期望 Book('三体', '刘慈欣', 2008)
repr(b)  # 期望 "Book('三体', '刘慈欣', 2008)"
b.title  # 期望 三体


##2
class BookShelf:
    """def __init__(self):
        self.title = []
        self.author = []
        self.year = []

    def __repr__(self):
        return f"BookShelf('{self.title}', '{self.author}', {self.year})"

    def add(self, book) -> None:
        self.title.append(book.title)
        self.author.append(book.author)
        self.year.append(book.year)

    def remove(self, title) -> bool:
        num = len(self.title)
        for i in range(num):
            if title == self.title[i]:
                self.title[:] = [x for x in range(num) if x != i]
                self.author[:] = [x for x in range(num) if x != i]
                self.year[:] = [x for x in range(num) if x != i]
                return True
        return False

    def find_by_author(self, name):
        names = []
        num = len(self.author)
        for i in range(num):
            if self.author[i] == name:
                names.append(self.title[i])
        return names"""

    def __init__(self):
        self.book = []

    def add(self, book) -> None:
        self.book.append(book)

    def remove(self, title):
        j = -1
        for i, b in enumerate(
            self.book
        ):  ##enumerate() 是 Python 中用于在遍历可迭代对象时同时获取索引和值的内置函数。
            if b.title == title:
                j = i
                break
        if j != -1:
            del self.book[j]
            return True
        else:
            return False

    def find_by_author(self, name):
        rights = []
        for b in self.book:
            if name == b.author:
                rights.append(b.title)
        return rights

    ##3
    def __len__(self):
        return len(self.book)

    def __iter__(self):
        return iter(self.book)


shelf = BookShelf()
shelf.add(Book("三体", "刘慈欣", 2008))
shelf.add(Book("球状闪电", "刘慈欣", 2004))
shelf.add(Book("活着", "余华", 1993))

print(len(shelf.find_by_author("刘慈欣")))  # 期望 2
print(shelf.find_by_author("莫言"))  # 期望 []
print(shelf.remove("活着"))  # 期望 True
print(shelf.remove("没有这本书"))  # 期望 False
print(len(shelf.find_by_author("余华")))
##这里重新认识了for语句for i in range(num):是遍历该对象的下标，而for i in self.author是遍历该元素本身，要想用同时得到索引和元素本身需要用enumerate

print(len(shelf))  # 期望 2
for b in shelf:
    print(b)  # 期望 三体 / 球状闪电 两行，按加入顺序
print([x.title for x in shelf])  # 期望 ['三体', '球状闪电']
b = Book("三体", "刘慈欣", 2008)
assert repr(b) == "Book('三体', '刘慈欣', 2008)"
shelf = BookShelf()
for x in [
    Book("三体", "刘慈欣", 2008),
    Book("球状闪电", "刘慈欣", 2004),
    Book("活着", "余华", 1993),
]:
    shelf.add(x)
assert len(shelf) == 3
assert len(shelf.find_by_author("刘慈欣")) == 2
assert shelf.remove("活着") is True
assert shelf.remove("没有这本书") is False
assert [x.title for x in shelf] == ["三体", "球状闪电"]
print("7 个 assert 全绿")  # 期望就打印这一行
