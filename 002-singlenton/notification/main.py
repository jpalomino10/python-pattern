from .factory import FactoryNotification


type = input("¿Qué tipo de notificación deseas usar? (email/sms): ").lower()


try:
    notificacion = FactoryNotification.create(type)
    notificacion.send("Este es un mensaje con método estático.")
except ValueError as e:
    print(e)
