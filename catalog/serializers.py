from rest_framework import serializers
from .models import Artist, Album, Song, AlbumSong

class SongInAlbumSerializer(serializers.ModelSerializer):
    title = serializers.CharField(source='song.title')
    track_number = serializers.IntegerField()

    class Meta:
        model = AlbumSong
        fields = ['title', 'track_number']

class AlbumSerializer(serializers.ModelSerializer):
    artist = serializers.CharField(source='artist.name')
    songs = serializers.SerializerMethodField()

    class Meta:
        model = Album
        fields = ['title', 'artist', 'release_year', 'songs']

    def get_songs(self, obj):
        album_songs = AlbumSong.objects.filter(album=obj).order_by('track_number')
        return SongInAlbumSerializer(album_songs, many=True).data

class ArtistSerializer(serializers.ModelSerializer):
    albums = AlbumSerializer(many=True)

    class Meta:
        model = Artist
        fields = ['name', 'albums']
