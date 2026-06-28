class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.status = "Available" 

    def borrow(self):
     if self.status == "Available":
            self.status = "Borrowed"
            print(f"CONFIRMATION: '{self.title}' is now checked out.")
     else:
         print("Sorry,", self.title, "is already borrowed.")

    def return_book(self):
        if self.status == "Borrowed":
            self.status = "Available"
            print(f"'{self.title}' has been successfully returned. Thank you!")
        else:
            print(f"'{self.title}' is already in the library.")

book1 = Book("Bibleland Expeditions", "Ebenezer Arthur")
book2 = Book("Kuksi's Pet Tales", "Ebenezer Arthur")
book3 = Book("Brain Buzz", "Ebenezer Arthur")

print("--- Library System Demonstration ---")

book1.borrow()
book2.borrow()

book3.borrow()

book1.return_book()

book3.return_book()