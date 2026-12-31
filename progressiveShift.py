"""
Advantages:
- Simple to understand and implement.
- Easy and quick to encrypt and decrypt messages.
- Requires no complex key management.
- Can be performed by hand without special equipment.
- More variation in letter substitutions than a traditional Caesar cipher.
- Preserves the original message's spaces and punctuation.

Disadvantages:
- Provides very little security and is unsuitable for protecting sensitive information.
- The shifting pattern is predictable because it increases by a fixed amount.
- Vulnerable to cryptanalysis because the shifting algorithm is simple.
- Does not provide meaningful protection against frequency analysis.
- Does not hide repeated patterns when the same letters occur at equivalent positions in the shift sequence.
- Does not use a secret key, making the encryption method relatively easy to identify and reverse.
"""


def progShift(text, direction=1):
    result = []

    for i, char in enumerate(text):
        # act on alphabet characters only
        if char.isalpha() and char.isascii():
            
            # check case sensitivity
            base = ord('A') if char.isupper() else ord('a')
            position = ord(char) - base

            shift_num = direction * (i + 1)
            shifted = (position + shift_num) % 26 # this gives ascii value of new one
            result.append(chr(shifted + base))
            
        else: result.append(char)

    return ''.join(result)


def progShiftEncrypt(text):
    return progShift(text, 1)


def progShiftDecrypt(text):
    return progShift(text, -1)
