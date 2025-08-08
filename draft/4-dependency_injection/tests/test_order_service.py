# tests/test_order_service.py
import pytest
from dependency_injector import providers
from services.order_service import OrderService
from tests.mocks.mock_product_repository import MockProductRepository
from tests.mocks.mock_order_repository import MockOrderRepository
from containers import Container

# Sobrescribimos el container para testing
Container.product_repository.override(providers.Singleton(MockProductRepository))
Container.order_repository.override(providers.Singleton(MockOrderRepository))


@pytest.mark.asyncio
async def test_place_order_success():
    service = OrderService(
        Container.product_repository(),
        Container.order_repository(),
    )
    order = await service.place_order(1, 2)
    assert order.quantity == 2
