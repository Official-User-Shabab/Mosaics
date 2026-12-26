
def vigenereEncrypt(plain_text, key):

    cipher_text = ""
    
    for i in range(0, len(plain_text)):
        
        char = i
        
        char %= len(key) # loops round the key

        # the below converts a letter into a number from 0–25
        plain_text_letter_num = ord(plain_text[i]) - ord('A')
        current_key_num = ord(key[char]) - ord('A')
            
        # keep result within the alphabet
        shifted_num = (plain_text_letter_num + current_key_num) % 26
        
        cipher_text += chr(shifted_num + ord('A')) # turns back to ascii
        
    return cipher_text

def vigenereDecrypt(cipher_text, key):

    plain_text = ""
    
    for i in range(0, len(cipher_text)):
        
        char = i
        
        char %= len(key) # loops round the key

        # the below converts a letter into a number from 0–25
        cipher_text_letter_num = ord(cipher_text[i]) - ord('A')
        current_key_num = ord(key[char]) - ord('A')
            
        # keep result within the alphabet
        shifted_num = (cipher_text_letter_num - current_key_num) % 26
        
        plain_text += chr(shifted_num + ord('A')) # turns back to ascii
        
    return plain_text
