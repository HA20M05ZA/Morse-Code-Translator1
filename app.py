print("="*25 +"\n  Morse Code Translation \n" + "="*25 )
morse_en = {"a": "*-", "b": "-***", "c": "-*-*", "d": "-**", "e": "*", "f": "**-*", "g": "--*", "h": "****", "i": "**",
            "j": "*---", "k": "-*-", "l": "*-**", "m": "--", "n": "-*", "o": "---", "p": "*--*", "q": "--*-",
            "r": "*-*", "s": "***", "t": "-", "u": "**-", "v": "***-", "w": "*--", "x": "-**-", "y": "-*--",
            "z": "--**"}
morse_ar = {"ا": "*-", "ب": "-***", "ت": "-", "ث": "-*-*", "ج": "*---", "ح": "****", "خ": "---", "د": "-**",
            "ذ": "--**", "ر": "*-*", "ز": "---*", "س": "***", "ش": "----", "ص": "-**-", "ض": "***-", "ط": "**-",
            "ظ": "-*--", "ع": "*-*-", "غ": "--*", "ف": "**-*", "ق": "--*-", "ك": "-*-", "ل": "*-**", "م": "--",
            "ن": "-*", "ه": "**-**", "و": "*--", "ي": "**", "ء": "*", "ئ": "*", "ؤ": "*", "ة": "**-**", "ى": "**",
            "إ": "*-", "أ": "*-"}

symbols = {"0": "-----", "1": "*----", "2": "**---", "3": "***--", "4": "****-", "5": "*****", "6": "-****",
           "7": "--***", "8": "---**", "9": "----*", " ": " ", ".": "*-*-*-", ",": "--**--", "،": "--**--",
           ";": "--**--", "؛": "--**--", ":": "---***", "?": "**--**", "!": "-*-*--", "-": "-****-", "/": "-**-*",
           "(": "-*--*-", ")": "-*--*-", '"': "*-**-*", "'": "*----*", "`": "*----*", "+": "*-*-*", "=": "-***-",
           "_": "**--*-", "$": "***-**-", "@": "*--*-*", "&": "*-***"}
def morse(text):
    morse_translation = []
    for i in text:
        if i in morse_en:
            morse_translation.append(morse_en[i])
        elif i in morse_ar:
            morse_translation.append(morse_ar[i])
        elif i in symbols:
            morse_translation.append(symbols[i])
        else:
            print(f"Warning: Unsupported character '{i}' found.")
            morse_translation.append("?")
              # Placeholder for unsupported characters
    return " ".join(morse_translation)
# Main program

start = True
while start:
    text = input("please enter a text: ")
    if text == "exit":
        print("Game over")
        start = False
        break
    else:
        translation = morse(text)
        print(translation)
            
