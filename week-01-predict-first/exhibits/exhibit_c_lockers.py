class Locker:
    def __init__(self, number):
        self.number = number
        self.is_open = False

    def open(self, code):
        if code == "1234":
            self.is_open = True
        return self.is_open

def open_all(lockers, code):
    for locker in lockers:
        return locker.open(code)

lockers = [Locker(1), Locker(2)]
print(open_all(lockers, "1234"))
print(lockers[1].is_open)

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
