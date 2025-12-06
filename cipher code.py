# ceaser cipher
import random
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def ceaser(original_text,shift_amount,ceaser_direction):
    cipher_char=""

    if ceaser_direction == "decode":
        shift_amount *= -1

    for letter in original_text:

        if letter not in alphabet:
            cipher_char += letter
        else:
            position = alphabet.index(letter) + shift_amount
            position %= len(alphabet)
            cipher_char += alphabet[position]   
    print(f"Here is the {ceaser_direction} result : {cipher_char}")

reagain = True
saved_shift = 0
while reagain:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()

    if direction == "encode":
        saved_shift = random.randint(1, 25)
     
    ceaser(original_text=text,shift_amount=saved_shift,ceaser_direction=direction)

    restart = (input("Type 'yes' for again or 'no' for exit: \n"))
    if restart == 'no':
        reagain = False
        print("THANK YOU FOR YOUR TIME")


