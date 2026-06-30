from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.selectors.warehouse_selector import WarehouseSelector
from organization_unit.services.warehouse_service import WarehouseApplicationService
from organization_unit.serializers.warehouse_serializer import (
    WarehouseCreateSerializer,
    WarehouseOutputSerializer,
    WarehouseUpdateSerializer,
)

class WarehouseViewSet(viewsets.GenericViewSet):

    def get_queryset(self):
        return WarehouseSelector().get_all()

    def get_serializer_class(self):
        if self.action == "create":
            return WarehouseCreateSerializer
        if self.action in ["update", "partial_update"]:
            return WarehouseUpdateSerializer
        return WarehouseOutputSerializer

    def list(self, request):
        serializer = self.get_serializer(self.get_queryset(), many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = WarehouseApplicationService().create(
            request.user,
            serializer.validated_data
        )
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)

    def update(self, request, pk=None):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = WarehouseApplicationService().update(
            request.user,
            pk,
            serializer.validated_data
        )
        return Response({"id": instance.id}, status=status.HTTP_200_OK)