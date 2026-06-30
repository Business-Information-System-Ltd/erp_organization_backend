from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.selectors.custodian_selector import CustodianSelector
from organization_unit.services.custodian_service import CustodianApplicationService
from organization_unit.serializers.custodian_serializer import (
    CustodianCreateSerializer,
    CustodianOutputSerializer,
    CustodianUpdateSerializer,
)


class CustodianViewSet(viewsets.GenericViewSet):

    def get_queryset(self):
        return CustodianSelector().get_all()

    def get_serializer_class(self):
        if self.action == "create":
            return CustodianCreateSerializer
        if self.action in ["update", "partial_update"]:
            return CustodianUpdateSerializer
        return CustodianOutputSerializer

    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        instance = CustodianApplicationService().create(
            request.user,
            serializer.validated_data
        )

        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)

    def update(self, request, pk=None):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        instance = CustodianApplicationService().update(
            request.user,
            pk,
            serializer.validated_data
        )

        return Response({"id": instance.id}, status=status.HTTP_200_OK)