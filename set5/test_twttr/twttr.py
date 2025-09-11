def shorten(word: str) -> str:
    return ''.join(c for c in word if c.lower() not in 'aeiou')

shorten('world')
