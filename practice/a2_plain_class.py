class Message:
    def __init__(self,text:str,sender:str,label=""):
        self.text = text
        self.sender = sender
        self.label = label

    def __repr__(self) -> str:
        return f"Message(sender: {self.sender}, message: {self.text}, label(optional): {self.label})"

    def word_count(self)-> int:
        return len(self.text.split())


if __name__ == "__main__":
    msg1= Message("Hi this is Adithi","Adithi")
    msg2 = Message("Please share the otp you will get to this mobile number 1234567",'VK-SBI')
    msg3 = Message("Please share the details with http://abcd-details.com",'VK-BGV-VERIF')
    msg4= Message("Hi this is Adithi","Adithi")
    print(msg1.__repr__(),msg2.__repr__(),msg3.__repr__())
    print(msg1.word_count(),msg2.word_count(),msg3.word_count())
    print(msg1 == msg4)

    print(id(msg1), id(msg4))
    print(msg1 is msg4)
    msg5 = msg1
    print(msg1 == msg5)
