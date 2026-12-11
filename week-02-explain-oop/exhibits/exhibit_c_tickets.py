class Ticket:
    def __init__(self, base):
        self.base = base

    def price(self):
        return self.base

class VIPTicket(Ticket):
    def price(self):
        return self.base + 50

class StudentTicket(Ticket):
    def get_price(self):
        return self.base * 0.5

tickets = [Ticket(40), VIPTicket(40), StudentTicket(40)]
total = 0
for ticket in tickets:
    total += ticket.price()
print(total)

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
