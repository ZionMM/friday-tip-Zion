class Book:
    def __init__(self, title):
        self.title = title
        self.on_loan = False

    def check_out(self):
        self.on_loan = True

novel = Book("Kindred")
memoir = Book("Becoming")
novel.check_out()
print(memoir.on_loan)

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
