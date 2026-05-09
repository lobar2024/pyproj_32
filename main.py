from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, to, message): pass

class EmailNotification(Notification):
    def send(self, to, message):
        print(f"  Email → {to}: {message}")

class SMSNotification(Notification):
    def send(self, to, message):
        print(f"  SMS → {to}: {message}")

class PushNotification(Notification):
    def send(self, to, message):
        print(f"  Push → {to}: {message}")

class NotificationFactory:
    _types = {
        "email": EmailNotification,
        "sms":   SMSNotification,
        "push":  PushNotification,
    }

    @classmethod
    def create(cls, ntype):
        klass = cls._types.get(ntype.lower())
        if not klass:
            raise ValueError(f"Noma'lum tur: {ntype}")
        return klass()

    @classmethod
    def register(cls, name, klass):
        cls._types[name] = klass

if __name__ == "__main__":
    for ntype in ["email", "sms", "push"]:
        n = NotificationFactory.create(ntype)
        n.send("ali@mail.com", "Salom!")
