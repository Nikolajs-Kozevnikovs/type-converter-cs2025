def string_to_ascii(s: str) -> list[int]:
    codes = []
    for ch in s:
        code = ord(ch)
        if code > 127:
            raise ValueError("Non-ASCII character detected")
        codes.append(code)
    print(codes)
    return codes


def ascii_to_string(codes: list[int]) -> str:
    chars = []
    for code in codes:
        if not (0 <= code <= 127):
            raise ValueError("ASCII code out of range")
        chars.append(chr(code))
    print("".join(chars))
    return "".join(chars)