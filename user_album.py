def make_album(artist_name, album_title, number_of_songs=None):
    """Build a dictionary describing a training music album."""
    album = {
        'artist' : artist_name.capitalize(),
        'title' : album_title.capitalize(),
    }

    if number_of_songs:
        album['songs'] = number_of_songs

    return album

while True:
    print("\nPlease enter album details,")
    print("(enter 'q' to quit)")

    artist = input("Artist name: ")

    if artist.lower() == 'q':
        break

    title = input("Album title: ")

    if title.lower() == 'q':
        break

    songs = int(input("Num of Albums: "))

    album_dict = make_album(artist, title, songs)

    print(f"\nCreated Album Profile:\n{album_dict}")