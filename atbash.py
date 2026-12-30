"""

"""

def atbash(plain_text):

    cipher_text = ""

    for i in range(len(plain_text)):

        position = ord(plain_text[i]) - ord('A')  # converts a letter into a number from 0–25

        shifted_num = 25 - position  # provides complementary letter position

        cipher_text += chr(shifted_num + ord('A'))  # turns back to ascii

    return cipher_text

