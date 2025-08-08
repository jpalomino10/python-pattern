# api/views.py
from rest_framework.response import Response
from rest_framework import status
from .models import Order
from .serializer import OrderSerializer
from services.order_service import OrderService
from adrf.viewsets import ViewSet
from containers import Container


def send_order_confirmation(order_id):
    print(f"Email enviado: Pedido {order_id} confirmado!")


class OrderViewSet(ViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    async def create(self, request):
        product_id = int(request.data.get("product"))
        quantity = int(request.data.get("quantity"))

        # Resolvemos las dependencias desde el container
        product_repo = Container.product_repository()
        order_repo = Container.order_repository()

        # Inyectamos las implementaciones concretas (Django ORM)
        order_service = OrderService(product_repo, order_repo)

        try:
            order = await order_service.place_order(product_id, quantity)
            # Si todo sale bien, se hace COMMIT aquí
            return Response(
                {
                    "success": f"Pedido {order.id} creado. Stock actual: {order.product.stock}"
                },
                status=status.HTTP_201_CREATED,
            )
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as e:
            # Cualquier error hará ROLLBACK automático
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
