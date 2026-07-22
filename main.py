class Function:

    def getString(self):
        self.l = input("enter string:")

    def printString(self):
        print(self.l.upper())
a = Function()
a.getString()
a.printString()
print("123")