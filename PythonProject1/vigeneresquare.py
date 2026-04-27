
def vigenere_header(alphabet):
    alpha_len = len(alphabet)
    print('|   ', end ='')
    for i in range(alpha_len):
        print(f"| {alphabet[i]}", end = ' ')
    print('|')
    print(f"{'|---'*(alpha_len + 1)}|")

def vigenere_sq(alphabet):
    alpha_len = len(alphabet)
    vigenere_header(alphabet)
    for shift in range(alpha_len):
        for i in range(alpha_len):
            if i == 0:
                c = alphabet[(i + shift) % alpha_len]
                print(f"| {c}", end = ' ')
                print(f"| {c}", end = ' ')
            else:
                print(f"| {alphabet[(i + shift) % alpha_len]}", end = ' ')

        print("|")

def letter_to_index(letter, alphabet:str):
    return alphabet.lower().index(letter.lower())

def index_to_letter(index, alphabet):
    if 0 <= index < len(alphabet):
        return alphabet[index]
    return ''

def vigenere_index(key_letter, plaintext_letter, alphabet):
    return (letter_to_index(key_letter, alphabet) +
    letter_to_index(plaintext_letter, alphabet)) % len(alphabet)

def encrypt_vigenere(key, plaintext, alphabet):
    cipher_text = ''
    key_index = 0
    for c in plaintext:
        if c.upper() in alphabet:
            cipher_text += index_to_letter(
                vigenere_index(key[key_index % len(key)], c, alphabet), alphabet
            )
            key_index += 1
    return cipher_text

# extra credit
def undo_vigenere_index(key_letter, cipher_letter, alphabet):
    return (letter_to_index(cipher_letter, alphabet) -
    letter_to_index(key_letter, alphabet)) % len(alphabet)

def decrypt_vigenere(key, cipher_text, alphabet):
    plain_text = ''
    for i, c in enumerate(cipher_text):
        if c.upper() in alphabet:
            plain_text += index_to_letter(
                undo_vigenere_index(key[i % len(key)], c, alphabet), alphabet
            )
    return plain_text

key = 'PURPLE'
alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
message = 'How is the weather?'

#vigenere_sq(alphabet)
#print(letter_to_index('H', alphabet))
#print(index_to_letter(7, alphabet))
#print(
   # index_to_letter(
       # vigenere_index('B', 'H', alphabet), alphabet)

#)
cipher = encrypt_vigenere(key, message, alphabet)

def main():
    key = 'PURPLE'
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    while True:
        print("\n--- Cipher Time ---")
        print("1) Encrypt :0")
        print("2) Decrypt :p")
        print("3) Quit >.<")

        choice = input("Select an option: ")

        if choice == '1':
            plaintext = input("Enter plain text: ")
            print("Encrypted:", encrypt_vigenere(key, plaintext, alphabet))
        elif choice == '2':
            cipher_text = input("Enter cipher text: ")
            print("Decrypted:", decrypt_vigenere(key, cipher_text, alphabet))
        #elif choice == '3':
            print("Fine whatever!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


main()