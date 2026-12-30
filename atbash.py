"""
Advantages:

Very easy to understand and use.
Does not require a key.
Quick to encrypt and decrypt messages.
Can be done by hand without any special tools.

Disadvantages:

Very easy to crack because the substitution pattern is fixed.
Provides very little security.
Letter frequencies remain the same, making it vulnerable to frequency analysis.
Anyone who knows the Atbash method can easily decode the message.
"""

def atbash(plain_text):

    cipher_text = ""

    for i in range(len(plain_text)):

        position = ord(plain_text[i]) - ord('A')  # converts a letter into a number from 0–25

        shifted_num = 25 - position  # provides complementary letter position

        cipher_text += chr(shifted_num + ord('A'))  # turns back to ascii

    return cipher_text

