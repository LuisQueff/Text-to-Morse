from  tkinter import *

BACKGROUND_COLOR = "#568ECC"

morse_code_dict = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.', '.': '.-.-.-', ',': '--..--', '?': '..--..',
    '/': '-..-.', '-': '-....-', '(': '-.--.', ')': '-.--.-', ' ': '  ',
    'Ñ': '--.--'
}

#----------------------------------------FUNCTIONALITY---------------------------------------#


def converter():
    text_to_convert = user_word.get().upper()
    code = []
    for char in text_to_convert:
        if char not in morse_code_dict:
            print(f'{char} is not a valid character')
            break
        else:
            code.append(morse_code_dict[char])
            morse = ' '.join(code)
    morse_code.insert(0, morse)
    print(morse)


#----------------------------------------UI SETUP--------------------------------------------#


window = Tk()
window.title("Text to Morse")
window.config(bg=BACKGROUND_COLOR, padx=100, pady=50)

word_label = Label(window, text = 'Enter the text to convert', font=('calibre',10, 'bold'), bg=BACKGROUND_COLOR)
user_word = Entry(window, font=('calibre', 10, 'normal'))
sub_btn=Button(window, text = 'Convert', command = converter)
morse_code = Entry(window, font=('calibre', 20, 'bold'), bg=BACKGROUND_COLOR)

word_label.grid(row=1, column=1, pady=(0, 10))
user_word.grid(row=2, column=1)
sub_btn.grid(row=3, column=1, pady=(20, 20))
morse_code.grid(row=4, column=1, pady=(10, 0))

window.mainloop()
