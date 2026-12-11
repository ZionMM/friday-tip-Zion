class Team:
    def __init__(self, name, players):
        self.name = name
        self.players = players

starters = ["Ana", "Ben"]
red = Team("Red", starters)
blue = Team("Blue", starters)
red.players.append("Cruz")
print(blue.players)

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
