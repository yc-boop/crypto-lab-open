"""Schnorr identification toy protocol. Not secure. For teaching only."""

# Small prime group demo parameters. Do not use in production.
P = 23
Q = 11
G = 2


def prove(secret_x: int, nonce_r: int, challenge_c: int) -> tuple[int, int]:
    commitment = pow(G, nonce_r, P)
    response = (nonce_r + challenge_c * secret_x) % Q
    return commitment, response


def verify(public_y: int, commitment: int, challenge_c: int, response: int) -> bool:
    left = pow(G, response, P)
    right = (commitment * pow(public_y, challenge_c, P)) % P
    return left == right


if __name__ == "__main__":
    secret_x = 4
    public_y = pow(G, secret_x, P)
    nonce_r = 7
    challenge_c = 3
    t, s = prove(secret_x, nonce_r, challenge_c)
    print("public y:", public_y)
    print("commitment:", t)
    print("response:", s)
    print("verified:", verify(public_y, t, challenge_c, s))
