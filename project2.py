# ==========================================================
# Cyber Security Project 2: Caesar Cipher Implementation
# ==========================================================

# 1. ENCRYPTION FUNCTION
def encrypt_text(plain_text, shift_key):
    cipher_text = ""
    
    # Loop through each character in the input text
    for char in plain_text:
        # Check if the character is an uppercase letter (A-Z)
        if char.isupper():
            # ord() converts character to its ASCII value (e.g., A = 65)
            # % 26 handles the wrap-around if the shift goes past 'Z'
            new_char = chr((ord(char) + shift_key - 65) % 26 + 65)
            cipher_text += new_char
            
        # Check if the character is a lowercase letter (a-z)
        elif char.islower():
            # 97 is the ASCII value for 'a'
            new_char = chr((ord(char) + shift_key - 97) % 26 + 97)
            cipher_text += new_char
            
        # If it is a space, number, or symbol, keep it as it is
        else:
            cipher_text += char
            
    return cipher_text


# 2. DECRYPTION FUNCTION
def decrypt_text(cipher_text, shift_key):
    decrypted_text = ""
    
    # Loop through each character in the encrypted text
    for char in cipher_text:
        if char.isupper():
            # Decryption is the exact reverse: subtract the shift_key instead of adding
            new_char = chr((ord(char) - shift_key - 65) % 26 + 65)
            decrypted_text += new_char
        elif char.islower():
            new_char = chr((ord(char) - shift_key - 97) % 26 + 97)
            decrypted_text += new_char
        else:
            decrypted_text += char
            
    return decrypted_text


# ==========================================================
# MAIN PROGRAM (Execution starts here)
# ==========================================================
print("--- DecodeLabs: Cyber Security Project 2 ---")

# Taking input from the user
user_message = input("Enter your secret message: ")
shift = int(input("Enter the shift key number (e.g., 3): "))

print("\n--- PROGRAM OUTPUT ---")

# Performing Encryption
encrypted_msg = encrypt_text(user_message, shift)
print(f"1. Encrypted Text (Ciphertext): {encrypted_msg}")

# Performing Decryption
decrypted_msg = decrypt_text(encrypted_msg, shift)
print(f"2. Decrypted Text (Original): {decrypted_msg}")