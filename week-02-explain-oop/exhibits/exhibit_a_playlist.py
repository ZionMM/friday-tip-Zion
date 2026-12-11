class Playlist:
    songs = []

    def __init__(self, name):
        self.name = name

    def add(self, song):
        self.songs.append(song)

road_trip = Playlist("Road Trip")
study = Playlist("Study")
road_trip.add("Golden")
print(len(study.songs))

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
