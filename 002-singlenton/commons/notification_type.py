NOTIFICATION_TYPES = {}


def register_type(type):
    print("type", type)

    def decorador(cls):
        NOTIFICATION_TYPES[type] = cls
        return cls

    return decorador
