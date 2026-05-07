"""AES-GCM demo using a maintained cryptography library."""

import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt(key: bytes, plaintext: bytes, associated_data: bytes = b"") -> tuple[bytes, bytes]:
    nonce = os.urandom(12)  # 96-bit nonce recommended for GCM
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, plaintext, associated_data)
    return nonce, ciphertext


def decrypt(key: bytes, nonce: bytes, ciphertext: bytes, associated_data: bytes = b"") -> bytes:
    aesgcm = AESGCM(key)
    return aesgcm.decrypt(nonce, ciphertext, associated_data)


if __name__ == "__main__":
    key = AESGCM.generate_key(bit_length=128)
    aad = b"course=crypto-lab"
    nonce, ct = encrypt(key, b"secret message", aad)
    pt = decrypt(key, nonce, ct, aad)
    print("nonce:", nonce.hex())
    print("ciphertext+tag:", ct.hex())
    print("plaintext:", pt.decode())
