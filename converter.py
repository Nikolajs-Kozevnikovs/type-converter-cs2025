# standard notation
def dec_to_bin(n: int) -> str:
    if n < 0:
        raise ValueError("dec_to_bin expects a non-negative integer")
    print(bin(n)[2:])
    return bin(n)[2:]

def bin_to_dec(b: str) -> int:
    print(int(b, 2))
    return int(b, 2)

def dec_to_hex(n: int) -> str:
    if n < 0:
        raise ValueError("dec_to_hex expects a non-negative integer")
    print(hex(n)[2:].upper())
    return hex(n)[2:].upper()

def hex_to_dec(h: str) -> int:
    print(int(h, 16))
    return int(h, 16)

def hex_to_bin(h: str) -> str:
    # Preserve 4-bit alignment per hex digit
    bits = []
    for digit in h:
        bits.append(format(int(digit, 16), "04b"))
    
    print(" ".join(bits))
    return " ".join(bits)


def bin_to_hex(b: str) -> str:
    # Pad to full nibbles
    padding = (-len(b)) % 4
    b = "0" * padding + b

    hex_digits = []
    for i in range(0, len(b), 4):
        hex_digits.append(format(int(b[i:i+4], 2), "X"))

    print("".join(hex_digits))
    return "".join(hex_digits)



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
