"""Tiny RSA toy implementation. Not secure. For teaching only."""

from math import gcd


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def modinv(a: int, m: int) -> int:
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError("inverse does not exist")
    return x % m


def generate_toy_keys(p: int = 61, q: int = 53, e: int = 17):
    n = p * q
    phi = (p - 1) * (q - 1)
    if gcd(e, phi) != 1:
        raise ValueError("e must be coprime with phi")
    d = modinv(e, phi)
    return (e, n), (d, n)


def encrypt_int(message: int, public_key: tuple[int, int]) -> int:
    e, n = public_key
    if not 0 <= message < n:
        raise ValueError("message must satisfy 0 <= message < n")
    return pow(message, e, n)


def decrypt_int(ciphertext: int, private_key: tuple[int, int]) -> int:
    d, n = private_key
    return pow(ciphertext, d, n)


if __name__ == "__main__":
    pub, priv = generate_toy_keys()
    m = 42
    c = encrypt_int(m, pub)
    print("public key :", pub)
    print("private key:", priv)
    print("message    :", m)
    print("ciphertext :", c)
    print("decrypted  :", decrypt_int(c, priv))
