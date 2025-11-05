from struct import calcsize


class Calculator:
    def __init__(self, op1: float, op2: float):
       self.__op1 = op1
       self.__op2 = op2
    def sum(self):
           return self.__op1 + self.__op2
    def sub(self):
           return self.__op1 - self.__op2
    def mul(self):
           return self.__op1 * self.__op2
    def div(self):

        if(self.__op2)==0:
            return "Blad, nie dziel przez 0"
        else:
           return self.__op1 / self.__op2




calculator = Calculator(1, 0)

print(calculator.sum())
print(calculator.sub())
print(calculator.div())
print(calculator.mul())