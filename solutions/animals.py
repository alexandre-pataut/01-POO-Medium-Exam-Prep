from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    @abstractmethod
    def speak(self) -> str:
        pass

    @abstractmethod
    def move(self) -> str:
        pass

    def describe(self) -> str:
        return f"{self.name} is {self.age} year(s) old."

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r}, age={self.age})"


class Dog(Animal):
    def speak(self) -> str:
        return f"{self.name} says: Woof!"

    def move(self) -> str:
        return f"{self.name} runs."


class Cat(Animal):
    def speak(self) -> str:
        return f"{self.name} says: Meow!"

    def move(self) -> str:
        return f"{self.name} sneaks."


class Bird(Animal):
    def speak(self) -> str:
        return f"{self.name} says: Tweet!"

    def move(self) -> str:
        return f"{self.name} flies."


class Kennel:
    def __init__(self):
        self._animals = []

    def add(self, animal: Animal) -> None:
        self._animals.append(animal)

    def remove(self, name: str) -> None:
        for i, animal in enumerate(self._animals):
            if animal.name == name:
                del self._animals[i]
                return
        raise ValueError(f"{name} not found in kennel")

    def feed_all(self) -> list[str]:
        return [animal.speak() for animal in self._animals]

    def __len__(self) -> int:
        return len(self._animals)

    def __iter__(self):
        return iter(self._animals)

    def __repr__(self) -> str:
        return f"Kennel({self._animals!r})"
