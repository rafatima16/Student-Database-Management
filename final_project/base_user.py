from abc import ABC, abstractmethod

class User(ABC):
    # Abstract class: A blueprint for sub-classes.
    # Student is a type of user.
    def __init__(self, name, age):
        self.name = name
        self.age = age 

    @abstractmethod
    def get_permissions(self):
        # Subclasses must define their own permissions.
        pass
