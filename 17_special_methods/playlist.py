# Topic 17 - Special methods (dunder methods)
# A Playlist that works with len(), "in", for loops and sorted()


class Song:
    def __init__(self, title, artist, seconds):
        self.title = title
        self.artist = artist
        self.seconds = seconds

    def __repr__(self):
        # for developers, shown in lists and in the REPL
        return f"Song('{self.title}', '{self.artist}', {self.seconds})"

    def __str__(self):
        # for users, used by print()
        minutes = self.seconds // 60
        secs = self.seconds % 60
        return f"{self.title} - {self.artist} ({minutes}:{secs:02d})"

    def __eq__(self, other):
        # two songs are equal if title and artist are same
        return self.title == other.title and self.artist == other.artist

    def __lt__(self, other):
        # "less than", sorted() uses this. Sort by title.
        return self.title < other.title


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        if song in self.songs:
            print(f"'{song.title}' is already in the playlist")
        else:
            self.songs.append(song)

    def __len__(self):
        return len(self.songs)

    def __contains__(self, song):
        return song in self.songs

    def __iter__(self):
        return iter(self.songs)

    def __repr__(self):
        return f"Playlist('{self.name}', {len(self)} songs)"

    def total_time(self):
        total = sum(song.seconds for song in self.songs)
        return f"{total // 60} min {total % 60} sec"


my_playlist = Playlist("Coding Music")
my_playlist.add(Song("Kesariya", "Arijit Singh", 268))
my_playlist.add(Song("Believer", "Imagine Dragons", 204))
my_playlist.add(Song("Tum Hi Ho", "Arijit Singh", 262))
my_playlist.add(Song("Perfect", "Ed Sheeran", 263))
my_playlist.add(Song("Believer", "Imagine Dragons", 204))   # duplicate, uses __eq__

print(my_playlist)                                  # __repr__
print("Songs:", len(my_playlist))                   # __len__
print("Total time:", my_playlist.total_time())
print()

# "in" uses __contains__ (and __eq__ to compare songs)
print("Has Perfect?", Song("Perfect", "Ed Sheeran", 263) in my_playlist)
print("Has Shape of You?", Song("Shape of You", "Ed Sheeran", 233) in my_playlist)
print()

# for loop uses __iter__, print uses __str__
print("Playlist order:")
for song in my_playlist:
    print(" ", song)
print()

# sorted() uses __iter__ + __lt__
print("Sorted by title:")
for song in sorted(my_playlist):
    print(" ", song)
print()

print("Shortest first:")
for song in sorted(my_playlist, key=lambda s: s.seconds):
    print(" ", song)
print()

# __repr__ is used when the song is inside a list
print(sorted(my_playlist)[:2])

# How len(x) works: Python just calls x.__len__()
print(len(my_playlist), my_playlist.__len__())
