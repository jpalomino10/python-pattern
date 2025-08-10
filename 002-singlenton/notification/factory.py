from abc import ABC, abstractmethod
from .services.notification_base import INotification
from .services.notification_email import NotificationEmail
from .services.notification_sms import NotificationSMS

NOTIFICATION_TYPES = {
    "email": NotificationEmail,
    "sms": NotificationSMS,
}


class FactoryNotification(ABC):
    @abstractmethod
    def create(type: str) -> INotification:
        clc = NOTIFICATION_TYPES.get(type)
        if not clc:
            raise ValueError(f"Tipo de notificación no soportado: {type}")
        return clc()
