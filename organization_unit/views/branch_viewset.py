
from rest_framework import viewsets, status
from rest_framework.response import Response
from organization_unit.selectors.branch_selector import BranchSelector
from organization_unit.services.branch_service import BranchApplicationService
from organization_unit.serializers.branch_serializer import (
    BranchCreateSerializer,
    BranchOutputSerializer,
    BranchUpdateSerializer,
)


class BranchViewSet(viewsets.GenericViewSet):
    queryset = BranchSelector().get_queryset()

    def get_serializer_class(self):
        if self.action == "create":
            return BranchCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return BranchUpdateSerializer
        return BranchOutputSerializer

    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        instance = BranchSelector().get_by_id(pk)
        if not instance:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # ✅ Service ကို သုံးမယ်ဆိုရင် ဒီလိုခေါ်ပါ
        instance = BranchApplicationService().create(request.user, serializer.validated_data)
        return Response({"id": instance.id}, status=status.HTTP_201_CREATED)

        # ✅ ဒါမှမဟုတ် ရိုးရိုး save လုပ်ချင်ရင် ဒီလိုရေးပါ
        # instance = serializer.save()
        # return Response({"id": instance.id}, status=status.HTTP_201_CREATED)