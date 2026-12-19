def make_shirt(size='large', message='I love Python'):

    """Sumarize custom shirt orders with default sizes and messages."""

    print(f"\nMaking a {size.title()} shirt with the printed message {message.title()}.")

make_shirt()

make_shirt('medium')

make_shirt('small', 'Over 9000!')