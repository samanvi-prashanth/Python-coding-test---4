class Book :
    def __init__(self,author,title) :
        self.author = author
        self.title = title
        self.is_borrowed = False
    def borrow(self) :
        self.is_borrowed = True
        print(self.title,'has been borrowed')
    def return_book(self) :
        self.is_borrowed = False
        print(self.title,'has been returned')
book1 = Book('J.K Rowling','Harry Potter and the Secret of Chambers')
book2 = Book('Robert Stevenson','Treasure Island')
book3 = Book('Mark Twain','The adventures of Tom Sawyer')
for book in (book1,book2,book3) :
    book.borrow()
    book.return_book()