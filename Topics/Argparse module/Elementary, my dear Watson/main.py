import argparse

def decode_Caesar_cipher(s, n):
    alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',.?!"
    s = s.strip()
    text = ''
    for c in s:
        text += alpha[(alpha.index(c) + n) % len(alpha)]
    print(text)


# Argument parser erstellen
parser = argparse.ArgumentParser()
parser.add_argument("--word")
parser.add_argument("--offset", type=int)

# Argumente parsen
args = parser.parse_args()

# Entschlüsseln (negativen Offset verwenden)
decode_Caesar_cipher(args.word, -args.offset)