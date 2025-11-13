from string import ascii_uppercase, ascii_lowercase

def caesar(plaintext, shift):
    lower_alphabet = ascii_lowercase 
    upper_alphabet = ascii_uppercase
    alphabet = lower_alphabet + upper_alphabet
    shifted_alphabet = lower_alphabet[shift:] + lower_alphabet[:shift] + upper_alphabet[shift:] + upper_alphabet[:shift]
    table = str.maketrans(alphabet, shifted_alphabet)
    return plaintext.translate(table)

def encryptRailFence(text, key):
    rail = [['\n' for i in range(len(text))]
                for j in range(key)]

    dir_down = None
    row, col = 0, 0

    for i in range(len(text)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False

        rail[row][col] = text[i]
        col += 1

        if dir_down:
            row += 1
        else:
            row -= 1

    result = ""
    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result += rail[i][j]
    return result

def decryptRailFence(cipher, key):
    rail = [['\n' for i in range(len(cipher))]
                for j in range(key)]

    dir_down = None
    row, col = 0, 0

    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False

        rail[row][col] = '*'  # Mark the position of the cipher
        col += 1

        if dir_down:
            row += 1
        else:
            row -= 1

    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if ((rail[i][j] == '*') and (index < len(cipher))):
                rail[i][j] = cipher[index]
                index += 1

    result = ""
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False

        if rail[row][col] != '\n':
            result += rail[row][col]
            col += 1

        if dir_down:
            row += 1
        else:
            row -= 1
    return result

