# containers.py
from dependency_injector import containers, providers
from repositories.django.product_repository import DjangoProductRepository
from repositories.django.order_repository import DjangoOrderRepository


class Container(containers.DeclarativeContainer):
    # Registramos las implementaciones concretas
    product_repository = providers.Singleton(
        DjangoProductRepository  # Implementación por defecto (Django ORM)
    )

    order_repository = providers.Singleton(
        DjangoOrderRepository  # Implementación por defecto (Django ORM)
    )

    # Podemos sobreescribirlas fácilmente para testing
    # mock_product_repository = providers.Singleton(
    #     MockProductRepository  # Implementación para tests
    # )
