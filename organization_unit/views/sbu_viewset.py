
# from organization_unit.selectors.sbu_selector import SBUSelector
# from organization_unit.services.sbu_service import SBUApplicationService
# from organization_unit.serializers.sbu_serializer import SBUCreateSerializer, SBUOutputSerializer
# from rest_framework import viewsets, status
# from rest_framework.response import Response

# class SBUViewSet(viewsets.GenericViewSet):
    
    
#     def get_queryset(self):
       
#         sbu_type = self.request.query_params.get("sbu_type")
#         return SBUSelector().list_by_type(sbu_type)

#     def get_serializer_class(self):
#         return SBUCreateSerializer if self.action == "create" else SBUOutputSerializer

#     def list(self, request):
#         queryset = self.get_queryset()
#         serializer = self.get_serializer(queryset, many=True)
#         return Response(serializer.data)

#     def create(self, request):
#         serializer = self.get_serializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         instance = SBUApplicationService().create(request.user, serializer.validated_data)
#         return Response({"id": instance.id}, status=status.HTTP_201_CREATED)
# sbu_viewset.py

from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action

from organization_unit.serializers.sbu_serializer import (
    SBUCreateSerializer,
    SBUUpdateSerializer,
    SBUOutputSerializer
)
from organization_unit.selectors.sbu_selector import SBUSelector
from organization_unit.services.sbu_service import SBUApplicationService
from organization_unit.models import SBU


class SBUViewSet(viewsets.GenericViewSet):
    queryset = SBU.objects.all()
    
    def get_serializer_class(self):
        if self.action == "create":
            return SBUCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return SBUUpdateSerializer
        return SBUOutputSerializer
    
    def list(self, request):
        filters = request.query_params
        data = SBUSelector().get_with_filters(filters)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        data = SBUSelector().get_by_id(pk)
        if not data:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(data)
        return Response(serializer.data)
    
    def create(self, request):
        serializer = SBUCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        entity = SBUApplicationService().create(
            user=request.user,
            data=serializer.validated_data
        )
        return Response(
            {"id": entity.id, "message": "SBU created successfully"},
            status=status.HTTP_201_CREATED
        )
    
    def update(self, request, pk=None):
        entity = SBUSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = SBUUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        updated = SBUApplicationService().update(
            user=request.user,
            sbu_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "SBU updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def partial_update(self, request, pk=None):
        entity = SBUSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = SBUUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated = SBUApplicationService().update(
            user=request.user,
            sbu_id=pk,
            data=serializer.validated_data
        )
        return Response(
            {"id": updated.id, "message": "SBU partially updated successfully"},
            status=status.HTTP_200_OK
        )
    
    def destroy(self, request, pk=None):
        entity = SBUSelector().get_by_id(pk)
        if not entity:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        SBUApplicationService().delete(request.user, pk)
        return Response(
            {"message": "SBU deleted successfully"},
            status=status.HTTP_200_OK
        )
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        data = SBUSelector().get_active()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_legal_entity(self, request):
        legal_entity_id = request.query_params.get('legal_entity_id')
        if not legal_entity_id:
            return Response({"error": "legal_entity_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        data = SBUSelector().get_by_legal_entity(legal_entity_id)
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)