# INCOMPLETE / Errors
from abc import *
class Options(ABC):
    def __init__(self):
        self._choices = {
            "Case Conversion Method":["cap","csf","low","swp","til","upr","!!!",],
        }
        self.new_text = ""
    
    def pickoption(self, order):
        self._order = order
        options = ""
        changes = ""
        for option in self._choices:
            options = f"{option}"
            for change in self._choices[option]:
                changes += f"{change}/"
            order = input(f"{options}: What do you want to do? ({changes}): ")
            
    @abstractmethod
    def checkoption(self):
        pass
            #if option == "Case Conversion Method":
#                CaseConversion(order,self.new_text)
#                if order == "cap":
#                    self.new_text = text.capitalize()
#                elif order == "csf":
#                    self.new_text = text.casefold()
#        return self.new_text, text

class CaseConversion(Options):
    def __init__(self, order):
        super().__init__()
        self.menu = {
            "cap": text.capitalize(),
            "csf": text.casefold(),
            "low": text.lower(),
            "swp": text.swapcase(),
            "til": text.title(),
            "upr": text.upper(),
            "!!!": text + "!!!!!!!!"*50,
        }
        self._order = order
    def checkoption(self,order):
        for type in self.menu:
            if type == order:
                new_text = self.menu[type]
        print(f"Old text: {text}\nNew Text: {new_text}")




text = input('Write Something.: ')
caseconvert = CaseConversion(text)
caseconvert.checkoption(text)