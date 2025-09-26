from src.models.repositories.interfaces.users_repository import UsersRepositoryInterface

class UserCreator:
    def __init__(self, users_repository: UsersRepositoryInterface): #Inversão da dependência - D Solid
        self.__user_repo = users_repository