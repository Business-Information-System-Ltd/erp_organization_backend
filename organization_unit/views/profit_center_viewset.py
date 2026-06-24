
from organization_unit.selectors.profit_center_selector import ProfitCenterSelector
from organization_unit.services.profit_center_service import ProfitCenterApplicationService
from organization_unit.serializers.profit_center_serializer import ProfitCenterCreateSerializer, ProfitCenterOutputSerializer
from rest_framework import viewsets, status
from rest_framework.response import Response

class ProfitCenterViewSet(viewsets.GenericViewSet):
    
   
    def get_queryset(self):
        return ProfitCenterSelector().get_queryset()

    def get_serializer_class(self):
        return ProfitCenterCreateSerializer if self.action == "create" else ProfitCenterOutputSerializer

    def list(self, request):
       
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = ProfitCenterApplicationService().create(request.user, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)