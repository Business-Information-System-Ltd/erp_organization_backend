
from organization_unit.selectors.sbu_selector import SBUSelector
from organization_unit.services.sbu_service import SBUApplicationService
from organization_unit.serializers.sbu_serializer import SBUCreateSerializer, SBUOutputSerializer
from rest_framework import viewsets, status
from rest_framework.response import Response

class SBUViewSet(viewsets.GenericViewSet):
    
    
    def get_queryset(self):
       
        sbu_type = self.request.query_params.get("sbu_type")
        return SBUSelector().list_by_type(sbu_type)

    def get_serializer_class(self):
        return SBUCreateSerializer if self.action == "create" else SBUOutputSerializer

    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = SBUApplicationService().create(request.user, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)