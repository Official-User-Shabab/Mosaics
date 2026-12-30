"""
Advantages:

Simple to understand and use.
Easy and quick to encrypt and decrypt messages.
Only requires a shift number as a key.
Can be done by hand without special equipment.

Disadvantages:

Very easy to crack because there are only 25 possible shifts.
Provides very little security.
Vulnerable to frequency analysis.
Does not hide patterns or repeated letters in the original message.
"""

def caesarEncrypt(text, shift):
    result = ""

    # expecting uppercase only
    for char in text:

    # working with alphabet only
        if char.isalpha():
            shifted = (ord(char) - ord('A') + shift) % 26 + ord('A')  # this gives ascii value of encrypted character
            result += chr(shifted)  # casted back into chr

        else: result += char

    return result


def caesarDecrypt(text, shift): return caesarEncrypt(text, -shift)
