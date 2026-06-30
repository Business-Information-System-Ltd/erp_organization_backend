from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.selectors.storage_location_selector import StorageLocationSelector
from organization_unit.services.storage_location_service import StorageLocationApplicationService
from organization_unit.serializers.storage_location_serializer import (
    StorageLocationCreateSerializer, StorageLocationOutputSerializer, StorageLocationUpdateSerializer
)


class StorageLocationViewSet(viewsets.GenericViewSet):

    def get_queryset(self):
        return StorageLocationSelector().get_all()

    def get_serializer_class(self):
        if self.action == "create":
            return StorageLocationCreateSerializer
        if self.action in ["update", "partial_update"]:
            return StorageLocationUpdateSerializer
        return StorageLocationOutputSerializer

    def list(self, request):
        qs = self.get_queryset()
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = StorageLocationApplicationService().create(
            request.user,
            serializer.validated_data
        )
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)

    def update(self, request, pk=None):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = StorageLocationApplicationService().update(
            request.user,
            pk,
            serializer.validated_data
        )
        return Response({"id": instance.id}, status=status.HTTP_200_OK)