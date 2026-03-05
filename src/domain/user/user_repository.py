from abc import ABC, abstractmethod
from domain.user.entity import User


class UserRepository(ABC):
    @abstractmethod
    def create(self, user: User) -> User:
        pass

    @abstractmethod
    def find_by_id(self, user_id: str) -> User | None:
        pass

    @abstractmethod
    def find_by_email(self, email: str) -> User | None:
        pass

    @abstractmethod
    def get_user_list(self, filters) -> any:
        pass

    @abstractmethod
    def update(self, user: User) -> any:
        pass

    @abstractmethod
    def soft_delete(self, email: str) -> any:
        pass
