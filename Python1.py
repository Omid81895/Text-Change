def option(text):
    choices = {
    "Case Conversion Method":["cap","csf","low","swp","til","upr","!!!",],
    "Alignment Methods": ["ctr", "ljt", "rjt", "ext", "f50"],
    }
    for choice in choices:
        changes = ''
        menu = choices[choice]
        for change in menu:
            changes += f"{change}/"
        question = input(f"{choice}: Pick an option. ({changes})")
        if choice == "Case Conversion Method":
            caseconverse(text,question)
            text = new_text
        elif choice == "Alignment Methods":
            alignment(text,question)
            text = new_text
        print(text)


def caseconverse(text,question):
    global new_text
    print(f"Old: {text}")
    if question == "cap":
        new_text = text.capitalize()
    elif question == "csf":
        new_text = text.casefold()
    else:
        new_text = text
    print(f"New: {new_text}")
    text = new_text
    return new_text

def alignment(text,question):
    global new_text
    print(f"Old:{text}")
    if question == "ctr":
        new_text = text.center(40,"*")
    print(f"New: {new_text}")
    return new_text

text = input('Write Something.: ')
new_text = text
option(text)
