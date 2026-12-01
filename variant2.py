import math


def find_valid_q(n: int) -> list[int]:
    if n < 1:
        raise ValueError("Число n должно быть натуральным (n >= 1).")

    limit = math.isqrt(n)
    result = []

    for q in range(1, limit + 1):
        q2 = q * q
        q3 = q2 * q
        if n % q2 == 0 and n % q3 != 0:
            result.append(q)

    return result


if __name__ == "__main__":
    n = int(input("Введите натуральное число n: "))
    qs = find_valid_q(n)
    print("Подходящие значения q:", qs)