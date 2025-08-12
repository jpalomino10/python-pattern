from .notification_base import INotification
from commons.notification_type import register_type

# class CreatorNotificationEmail(CreatorNotification):
#     def create_notification(self) -> INotification:
#         return NotificationEmail()


@register_type("email")
class NotificationEmail(INotification):
    def send(self, msg):
        print(f"[NotificationEmail] Enviando Email: {msg}")
