from .notification_base import INotification

# class CreatorNotificationSMS(CreatorNotification):
#     def create_notification(self) -> INotification:
#         return NotificationSMS()


class NotificationSMS(INotification):
    def send(self, msg):
        print(f"Enviando SMS: {msg}")
