from django.db import models

class Artist(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Song(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title

class Album(models.Model):
    title = models.CharField(max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='albums')
    release_year = models.PositiveIntegerField()

    songs = models.ManyToManyField(Song, through='AlbumSong', related_name='albums')

    def __str__(self):
        return f"{self.title} ({self.release_year})"

class AlbumSong(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE)
    song = models.ForeignKey(Song, on_delete=models.CASCADE)
    track_number = models.PositiveIntegerField()

    class Meta:
        unique_together = ('album', 'song')

    def __str__(self):
        return f"{self.song.title} in {self.album.title} track #{self.track_number}"
