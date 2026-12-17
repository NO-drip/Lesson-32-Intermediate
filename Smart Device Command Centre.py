from abc import ABC, abstractmethod
class SmartDevice(ABC):
    def show_device(self, device):
        print(f"The devices name is {device}")

    @abstractmethod
    def turn_on(self):
        pass

class Smartlight(SmartDevice):
    def turn_on(self):
        print("Your Smartlight is now turned on.")

class SmartFan(SmartDevice):
    def turn_on(self):
        print("Your SmartFan is now turned on.")

class SmartSpeaker(SmartDevice):
    def turn_on(self):
        print("Your SmartSpeaker is now turned on.")

x = Smartlight()
x.show_device("Phillips Hue Light")
x.turn_on()

y = SmartFan()
y.show_device("Temperature controlled fan")
y.turn_on()

a = SmartSpeaker()
a.show_device("Alexa Echo Dot")
a.turn_on()

class SecurityCamera:
    def check_status(self):
        print("Your Security Camera is now functioning and in action.")


class Doorlock:
    def check_status(self):
        print("Your Doorlock is now active and locked.")


Arlo = SecurityCamera()
Ring = Doorlock()



lop = [Arlo, Ring]
for x in lop:
    x.check_status()



