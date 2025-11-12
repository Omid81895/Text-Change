# WORK IN PROGRESS
def option(text):
    choices = {
    "Case Conversion Methods":["cap","csf","low","swp","til",
                              "upr","!!!",],
    "Alignment Methods": ["ctr", "ljt", "rjt", "ext", "f50"],
    "Split & Join Methods": ["tsp", "spt", "rsp", "spl", "jin", 
                             "prt", "rpt", "rpr", "rsu"],
    "Boolean Methods": ["aln", "alp", "dig", "low", "nmc", "spc", 
                       "til", "upr","asc", "dcm","id", "prt"],
    "Find & Replace Methods": ["cnt","fnd", "ind", "rpc", "rfd", "rin",
                               "stw", "enw"],
    }
    for choice in choices:
        changes = ''
        menu = choices[choice]
        for change in menu:
            changes += f"{change}/"
        question = input(f"{choice}: Pick an option. ({changes})")
        if choice == "Case Conversion Methods":
            caseconverse(text,question)
            text = new_text
        elif choice == "Alignment Methods":
            alignment(text,question)
            text = new_text
        elif choice == "Split & Join Methods":
            splitandjoin(text,question)
            text = new_text
        elif choice == "Boolean Methods":
            booleanmethod(text,question)
        elif choice == "Find & Replace Methods":
            findreplace(text,question)
            text = new_text
        

#Case Conversion
def caseconverse(text,question):
    global new_text
    print(f"Old: {text}")
    if question == "cap":
        new_text = text.capitalize() 
    elif question == "csf":
        new_text = text.casefold()
    elif question == "low":
        new_text = text.lower()
    elif question == "swp":
        new_text = text.swapcase()
    elif question == "til":
        new_text = text.title()
    elif question == "upr":
        new_text = text.upper()
    elif question == "!!!":
        new_text = "!" * 50
    else:
        new_text = text
    print(f"New: {new_text}")
    text = new_text
    return new_text

#Alignment
def alignment(text,question):
    global new_text
    print(f"Old:{text}")
    if question == "ctr":
        new_text = text.center(40,"*")
    elif question == "ljt":
        new_text = text.ljust(40,".")
    elif question == "rjt":
        new_text = text.rjust(40,".")
    elif question == "ext":
        new_text = text.expandtabs(10)
    elif question == "f50":
        new_text = text.strip().zfill(50)
    print(f"New: {new_text}")
    return new_text

#Split & Join
def splitandjoin(text,question):
    global new_text
    print(f"Old:{text}")
    if question == "tsp":
        new_text = text.strip().split()
    elif question == "spt":
        new_text = text.split()
    elif question == "rsp":
        new_text = text.strip().rsplit()
    elif question == "spl":
        new_text = text.splitlines()
    elif question == "jin":
        new_text = "!!!!!!".join(text)
    elif question == "prt":
        new_text = text.partition("Python")
    elif question == "rpt":
        new_text = text.rpartition('Python')
    elif question == "rpr":
        new_text = text.removeprefix(" Hello")
    elif question == "rsu":
        new_text = text.removesuffix("123! ")
    print(f"New: {new_text}")
    return new_text

#Boolean Method
def booleanmethod(text, question):
    choices = {
        "aln" : text.isalnum(), 
        "alp": text.isalpha(), 
        "dig": text.isdigit(), 
        "low": text.islower(), 
        "nmc": text.isnumeric(), 
        "spc": text.isspace(), 
        "til": text.istitle(), 
        "upr": text.isupper(),
        "asc": text.isascii(), 
        "dcm": text.isdecimal(),
        "id": text.isidentifier(), 
        "prt": text.isprintable(),
    }
    for choice in choices:
        if question == choice:
            ans = choices[choice]
            print(f"{choice}: {ans}")

#Find & Replace Methods
def findreplace(text,question):
    global new_text
    choices = {
        "cnt": text.count("o"),
        "fnd" : text.find("Python"), 
        "ind" : text.index("Python"),  
        "rfd" : text.rfind("o"), 
        "rin" : text.rindex("o"),
    }
    choices1 = {
        "rpc" : text.replace("Python", "Java"),
        "stw" : text.startswith("Hello,"), 
        "enw" : text.endswith("123!")
    }
    for choice in choices:
        if question == choice:
            ans = choices[choice]
            print(f"{choice}: {ans}")
        else:
            pass
    for choice1 in choices1:
        if question == choice1:
            new_text = choices1[choice1]
            print(f"New: {new_text}")
        return new_text


text = input('Write Something.: ')
new_text = text
option(text)
trans_table = str.maketrans("abcABC", "123123", "hoHO")
translate_text = text.translate(trans_table)
print(f"Text : {text}\nTranslated: {translate_text}")
