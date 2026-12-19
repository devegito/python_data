def make_shirt(size, message):
    """Summarize the size and printed message of a custom shirt."""

    print(f"\nMaking a {size.title()} shirt with the printed message: {message.capitalize()}.")

make_shirt('medium', 'Over 9000')

make_shirt(message='super saiyan', size='Large')