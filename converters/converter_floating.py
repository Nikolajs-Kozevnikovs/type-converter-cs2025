def bin_to_dec_float(bits: str, layout: str = "seeemmmm") -> float:
    if len(bits) != len(layout):
        raise ValueError("Bits and layout must have the same length")

    # --- extract fields ---
    sign_bits = []
    exp_bits = []
    mant_bits = []

    for b, l in zip(bits, layout):
        if l == "s":
            sign_bits.append(b)
        elif l == "e":
            exp_bits.append(b)
        elif l == "m":
            mant_bits.append(b)
        else:
            raise ValueError(f"Invalid layout character: {l}")

    if len(sign_bits) != 1:
        raise ValueError("Layout must contain exactly one sign bit")

    # --- sign ---
    s = int(sign_bits[0])
    sign = -1 if s == 1 else 1

    # --- exponent ---
    k = len(exp_bits)
    e_unsigned = int("".join(exp_bits), 2)
    bias = 2 ** (k - 1)
    exponent = e_unsigned - bias

    # --- mantissa (explicit fraction) ---
    mantissa = 0.0
    for i, bit in enumerate(mant_bits, start=1):
        if bit == "1":
            mantissa += 2 ** (-i)

    # --- final value ---
    print(sign * (2 ** exponent) * mantissa)
    return sign * (2 ** exponent) * mantissa
