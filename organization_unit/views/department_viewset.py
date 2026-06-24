
from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.selectors.department_selector import DepartmentSelector
from organization_unit.services.department_service import DepartmentApplicationService
from organization_unit.serializers.department_serializer import (
    DepartmentCreateSerializer,
    DepartmentOutputSerializer,
)


class DepartmentViewSet(viewsets.GenericViewSet):
    
    def get_queryset(self):
        return DepartmentSelector().get_queryset()

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return DepartmentCreateSerializer
        return DepartmentOutputSerializer

    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        instance = DepartmentSelector().get_by_id(pk)
        if not instance:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = DepartmentApplicationService().create(request.user, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)

    def update(self, request, pk=None):
        serializer = self.get_serializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        instance = DepartmentApplicationService().update(request.user, pk, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_200_OK)