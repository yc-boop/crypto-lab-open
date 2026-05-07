"""SHA-256 avalanche effect demo."""

from hashlib import sha256


def digest_hex(message: str) -> str:
    return sha256(message.encode('utf-8')).hexdigest()


def bit_difference(hex_a: str, hex_b: str) -> int:
    a = int(hex_a, 16)
    b = int(hex_b, 16)
    return (a ^ b).bit_count()


if __name__ == "__main__":
    m1 = "hello world"
    m2 = "hello worle"
    h1 = digest_hex(m1)
    h2 = digest_hex(m2)
    print(m1, h1)
    print(m2, h2)
    print("different bits:", bit_difference(h1, h2), "/ 256")
