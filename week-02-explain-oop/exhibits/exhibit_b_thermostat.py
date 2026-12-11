class Thermostat:
    def __init__(self, temp):
        self._temp = temp

    @property
    def temp(self):
        return self._temp

    @temp.setter
    def temp(self, value):
        if value < 50 or value > 90:
            raise ValueError("Out of range")
        self.temp = value

home = Thermostat(68)
home.temp = 72
print(home.temp)

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
