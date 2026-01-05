# twos-complement
def bin_to_dec_twos(b: str, bits: int) -> int:
    value = int(b, 2)
    if b[0] == '1':
        value -= (1 << bits)

    print(value)
    return value

def dec_to_bin_twos(n: int, bits: int) -> str:
    if n < 0:
        n = (1 << bits) + n

    print(format(n, f'0{bits}b'))
    return format(n, f'0{bits}b')