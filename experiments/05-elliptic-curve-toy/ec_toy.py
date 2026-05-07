"""Toy elliptic curve operations over a small finite field. Not secure."""

from dataclasses import dataclass

P = 97
A = 2
B = 3
INF = None


@dataclass(frozen=True)
class Point:
    x: int
    y: int


def inv_mod(x: int, p: int = P) -> int:
    return pow(x % p, -1, p)


def is_on_curve(point: Point | None) -> bool:
    if point is INF:
        return True
    return (point.y * point.y - (point.x ** 3 + A * point.x + B)) % P == 0


def add(p1: Point | None, p2: Point | None) -> Point | None:
    if p1 is INF:
        return p2
    if p2 is INF:
        return p1
    if p1.x == p2.x and (p1.y + p2.y) % P == 0:
        return INF

    if p1 == p2:
        slope = (3 * p1.x * p1.x + A) * inv_mod(2 * p1.y) % P
    else:
        slope = (p2.y - p1.y) * inv_mod(p2.x - p1.x) % P

    x3 = (slope * slope - p1.x - p2.x) % P
    y3 = (slope * (p1.x - x3) - p1.y) % P
    result = Point(x3, y3)
    assert is_on_curve(result)
    return result


def scalar_mul(k: int, point: Point | None) -> Point | None:
    result = INF
    addend = point
    while k:
        if k & 1:
            result = add(result, addend)
        addend = add(addend, addend)
        k >>= 1
    return result


if __name__ == "__main__":
    g = Point(3, 6)
    print("G on curve:", is_on_curve(g))
    print("2G:", scalar_mul(2, g))
    print("7G:", scalar_mul(7, g))
