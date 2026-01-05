def _excess_bias(bits: int) -> int:
    return (1 << (bits - 1)) - 1


def bin_to_dec_excess(b: str, bits: int) -> int:
    if len(b) != bits:
        raise ValueError("Binary string length must match bit width")

    bias = _excess_bias(bits)
    return int(b, 2) - bias


def dec_to_bin_excess(n: int, bits: int) -> str:
    bias = _excess_bias(bits)
    value = n + bias

    if value < 0 or value >= (1 << bits):
        raise ValueError("Value out of range for given bit width")

    return format(value, f"0{bits}b")
