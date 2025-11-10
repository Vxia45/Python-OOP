from abc import ABC, abstractmethod

class Message(ABC):
    @abstractmethod
    def send():
        pass

class EmailMessage(Message):
    def send(self):
        print("Send email")

class SMSMessage(Message):
    def send(self):
        print("Send SMS message")

e = EmailMessage()
s = SMSMessage()

e.send()
s.send()