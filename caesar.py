"""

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
