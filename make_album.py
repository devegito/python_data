def make_album(artist_name, album_title, number_of_songs=''):
    """Build a dictionary describing a training music album."""
    album = {
        'artist' : artist_name.title(),
        'title' : album_title.title(),
    }

    if number_of_songs:
        album['songs'] = number_of_songs

    return album

album_goku = make_album('goku', 'saiyan power')

album_vegeta = make_album('vegeta', 'pride of the prince')

album_piccolo = make_album('piccolo', 'namekian harmony')

album_bulma = make_album('bulma', 'capsule beats', number_of_songs=12)

print(f"\nGOKU'S ALBUM:\n{album_goku}")
print(f"\nVEGETA'S ALBUM:\n{album_vegeta}")
print(f"\nPICCOLO'S ALBUM:\n{album_piccolo}")
print(f"\nBULMA'S ALBUM:\n{album_bulma}")