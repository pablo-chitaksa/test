
class HelloWorld:
     def __init__(self, txt):
         self.txt = txt
         if txt == "print":
             print("HelloWorld")
         else:
             print(f"{txt}")