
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
while True:
    lang = input("Enter the language that you want(en/ar/symbols) or type 'exit' to quit: ")
    if lang == "exit":
        print("Finish")
        break
    text = input("please enter the text to translate: ")
    result = []
    if lang == "en":
        selected_dict = morse_en
    elif lang == "ar":
        selected_dict = morse_ar
    elif lang == "symbols":
        selected_dict = symbols
    elif lang == "ar" and lang == "en" and lang == "symbols":
        print("your message has mixed language ")
        continue
    else:
        print("your message include unsupported letters")
        continue
 # Convert each character
    for char in text:
        if char.lower() in selected_dict:  # for English letters, use lower()
            result.append(selected_dict [char.lower()])
        else:
            result.append("|")  # unknown character

    # Join and print
    morse_text = " ".join(result)
    print("Morse code:", morse_text)