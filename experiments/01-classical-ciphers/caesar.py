"""Caesar cipher toy implementation for teaching."""

ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def shift_char(ch: str, key: int) -> str:
    if ch.lower() not in ALPHABET:
        return ch
    base = ord('A') if ch.isupper() else ord('a')
    return chr((ord(ch) - base + key) % 26 + base)


def encrypt(plaintext: str, key: int) -> str:
    return ''.join(shift_char(ch, key) for ch in plaintext)


def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


if __name__ == "__main__":
    msg = "Attack at dawn"
    key = 3
    ct = encrypt(msg, key)
    print("plaintext :", msg)
    print("ciphertext:", ct)
    print("decrypted :", decrypt(ct, key))
