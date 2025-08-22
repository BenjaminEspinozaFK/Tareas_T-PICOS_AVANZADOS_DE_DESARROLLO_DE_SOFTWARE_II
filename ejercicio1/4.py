# Refactorizado ISP
from abc import ABC, abstractmethod

class Workable(ABC):
    @abstractmethod
    def work(self) -> None: ...

class Eatable(ABC):
    @abstractmethod
    def eat(self) -> None: ...

class Attendee(ABC):
    @abstractmethod
    def attend_meeting(self) -> None: ...

class HumanWorker(Workable, Eatable, Attendee):
    def work(self) -> None:
        print("Trabajando")
    def eat(self) -> None:
        print("Almorzando")
    def attend_meeting(self) -> None:
        print("Asistiendo a reunión")

class Robot(Workable):
    def work(self) -> None:
        print("Produciendo")

if __name__ == "__main__":
    r = Robot()
    r.work()
    # r.eat()  # No existe, correcto
