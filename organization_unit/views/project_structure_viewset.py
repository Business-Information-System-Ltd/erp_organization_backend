
from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.selectors.project_structure_selector import ProjectStructureSelector
from organization_unit.services.project_structure_service import ProjectStructureApplicationService
from organization_unit.serializers.project_structure_serializer import (
    ProjectStructureCreateSerializer,
    ProjectStructureOutputSerializer,
    ProjectStructureUpdateSerializer,
)


class ProjectStructureViewSet(viewsets.GenericViewSet):

    def get_queryset(self):
        return ProjectStructureSelector().get_all()

    def get_serializer_class(self):
        if self.action == "create":
            return ProjectStructureCreateSerializer
        if self.action in ["update", "partial_update"]:
            return ProjectStructureUpdateSerializer
        return ProjectStructureOutputSerializer

    def list(self, request):
        serializer = self.get_serializer(self.get_queryset(), many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = ProjectStructureApplicationService().create(
            request.user,
            serializer.validated_data
        )
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)

    def update(self, request, pk=None):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = ProjectStructureApplicationService().update(
            request.user,
            pk,
            serializer.validated_data
        )
        return Response({"id": instance.id}, status=status.HTTP_200_OK)
        serializer.is_valid(raise_exception=True)
        instance = ProjectStructureApplicationService().update(request.user, pk, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_200_OK)