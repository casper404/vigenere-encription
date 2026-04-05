import string

str_for_encryption = 'This is a message for encryption by Vigenere cipher'.lower()
alphabet = string.ascii_lowercase
secret = 'secret'.lower()

def cipher(message, secret, alphabet, mode='encrypt'):
    if not secret:
        raise ValueError("Secret is empty")

    for _ in secret:
        if _ not in alphabet:
            raise ValueError("Secret contains invalid characters")

    ops = {
        'encrypt': lambda x, y: x + y,
        'decrypt': lambda x, y: x - y,
    }

    if mode not in ops:
        raise ValueError("Invalid mode")

    char_to_index = {c: i for i, c in enumerate(alphabet)}
    len_alphabet = len(alphabet)
    output_message = []
    caret = 0

    for char in message:
        if char in char_to_index:
            alphabet_index = char_to_index[char]
            secret_index = char_to_index[secret[caret % len(secret)]]
            new_index = ops[mode](alphabet_index, secret_index) % len_alphabet
            output_message.append(alphabet[new_index])
            caret += 1
        else:
            output_message.append(char)

    return ''.join(output_message)

encrypted = cipher(str_for_encryption, secret, alphabet, 'encrypt')
decrypted = cipher(encrypted, secret, alphabet, 'decrypt')

print(f"Original message: {str_for_encryption}")
print(f"Encripted message: {encrypted}")
print(f"Decripted message: {decrypted}")


