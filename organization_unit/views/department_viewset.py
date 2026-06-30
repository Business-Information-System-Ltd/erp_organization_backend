
# from rest_framework import viewsets, status
# from rest_framework.response import Response
# from organization_unit.selectors.department_selector import DepartmentSelector
# from organization_unit.services.department_service import DepartmentApplicationService
# from organization_unit.serializers.department_serializer import (
#     DepartmentCreateSerializer,
#     DepartmentOutputSerializer,
# )


# class DepartmentViewSet(viewsets.GenericViewSet):
    
#     def get_queryset(self):
#         return DepartmentSelector().get_queryset()

#     def get_serializer_class(self):
#         if self.action in ["create", "update", "partial_update"]:
#             return DepartmentCreateSerializer
#         return DepartmentOutputSerializer

#     def list(self, request):
#         queryset = self.get_queryset()
#         serializer = self.get_serializer(queryset, many=True)
#         return Response(serializer.data)

#     def retrieve(self, request, pk=None):
#         instance = DepartmentSelector().get_by_id(pk)
#         if not instance:
#             return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
#         serializer = self.get_serializer(instance)
#         return Response(serializer.data)

#     def create(self, request):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         instance = DepartmentApplicationService().create(request.user, serializer.validated_data)
#         return Response({"id": instance.id}, status=status.HTTP_201_CREATED)

#     def update(self, request, pk=None):
#         serializer = self.get_serializer(data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         instance = DepartmentApplicationService().update(request.user, pk, serializer.validated_data)
#         return Response({"id": instance.id}, status=status.HTTP_200_OK)
# department_viewset.py

from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action

from organization_unit.serializers.department_serializer import (
    DepartmentCreateSerializer,
    DepartmentUpdateSerializer,
    DepartmentOutputSerializer
)
from organization_unit.selectors.department_selector import DepartmentSelector
from organization_unit.services.department_service import DepartmentApplicationService
from organization_unit.models import Department


class DepartmentViewSet(viewsets.GenericViewSet):
    queryset = Department.objects.all()
    
    def get_serializer_class(self):
        if self.action == "create":
            return DepartmentCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return DepartmentUpdateSerializer
        return DepartmentOutputSerializer
    
    def list(self, request):
        filters = request.query_params
        data = DepartmentSelector().get_with_filters(filters)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        data = DepartmentSelector().get_by_id(pk)
        if not data:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(data)
        return Response(serializer.data)
    
    def create(self, request):
        serializer = DepartmentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        entity = DepartmentApplicationService().create(
            user=request.user,
            data=serializer.validated_data
        )
        return Response(
            {"id": entity.id, "message": "Department created successfully"},
            status=status.HTTP_201_CREATED
        )
    
    def update(self, request, pk=None):
        entity = DepartmentSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = DepartmentUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = DepartmentApplicationService().update(
            user=request.user,
            dept_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Department updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def partial_update(self, request, pk=None):
        entity = DepartmentSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = DepartmentUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = DepartmentApplicationService().update(
            user=request.user,
            dept_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "Department partially updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def destroy(self, request, pk=None):
        entity = DepartmentSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        DepartmentApplicationService().delete(request.user, pk)
        return Response(
            {"message": "Department deleted successfully"},
            status=status.HTTP_200_OK
        )
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        data = DepartmentSelector().get_active()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_branch(self, request):
        branch_id = request.query_params.get('branch_id')
        if not branch_id:
            return Response({"error": "branch_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        data = DepartmentSelector().get_by_branch(branch_id)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def children(self, request, pk=None):
        data = DepartmentSelector().get_children(pk)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)