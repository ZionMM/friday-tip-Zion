class Member:
    def __init__(self, name, visits_left):
        self.name = name
        self.visits_left = visits_left

class Gym:
    def __init__(self):
        self.members = {}

    def check_in(self, name):
        member = self.members.get(name)
        if member is None:
            raise ValueError("Not a member")
        if member.visits_left == 0:
            raise ValueError("No visits left")
        member.visits_left -= 1
        return member

gym = Gym()
gym.members["Ana"] = Member("Ana", 3)
print(gym.check_in("Ana").visits_left)

# Follow One Action, out loud: Trigger, Object, Method, Check, State change.
# Trigger:
# Object:
# Method:
# Check:
# State change:
