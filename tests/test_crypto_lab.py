import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(path: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def test_caesar_roundtrip():
    caesar = load_module('experiments/01-classical-ciphers/caesar.py', 'caesar')
    plaintext = 'Attack at dawn!'
    ciphertext = caesar.encrypt(plaintext, 3)
    assert ciphertext == 'Dwwdfn dw gdzq!'
    assert caesar.decrypt(ciphertext, 3) == plaintext


def test_hash_bit_difference():
    avalanche = load_module('experiments/02-hash-functions/avalanche.py', 'avalanche')
    h1 = avalanche.digest_hex('hello world')
    h2 = avalanche.digest_hex('hello worle')
    assert avalanche.bit_difference(h1, h2) > 0


def test_rsa_toy_roundtrip():
    rsa = load_module('experiments/04-rsa-toy/rsa_toy.py', 'rsa_toy')
    pub, priv = rsa.generate_toy_keys()
    assert rsa.decrypt_int(rsa.encrypt_int(42, pub), priv) == 42


def test_ec_point_operations():
    ec = load_module('experiments/05-elliptic-curve-toy/ec_toy.py', 'ec_toy')
    g = ec.Point(3, 6)
    assert ec.is_on_curve(g)
    assert ec.is_on_curve(ec.scalar_mul(7, g))


def test_schnorr_toy():
    schnorr = load_module('experiments/06-zero-knowledge-toy/schnorr_toy.py', 'schnorr_toy')
    secret_x = 4
    public_y = pow(schnorr.G, secret_x, schnorr.P)
    t, s = schnorr.prove(secret_x, nonce_r=7, challenge_c=3)
    assert schnorr.verify(public_y, t, 3, s)
