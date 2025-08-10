from abc import ABC, abstractmethod


class INotification(ABC):
    @abstractmethod
    def send(self, mensaje):
        pass


# class CreatorNotification(ABC):
#     @abstractmethod
#     def create_notification(self):
#         pass

#     def send(self, mensaje):
#         notificacion = self.create_notification()
#         notificacion.send(mensaje)
