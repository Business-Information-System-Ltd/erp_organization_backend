
from rest_framework import serializers
from organization_unit.models import Branch
from organization_unit.models.country import Country


class BranchCreateSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = Branch
        fields = [
            'branch_code',
            'branch_name',
            'country',
            'region',
             'legal_entity',
            'zone',
            'branch_manager',
            'city',
            'address',
            'default_cost_center',
            'default_profit_center',
            'is_active',
        ]
        # legal_entity နဲ့ branch_type ကို မထည့်ပါနဲ့


class BranchOutputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = [
            'id',
            'branch_code',
            'branch_name',
            'country',
            'region',
            'legal_entity',
            'zone',
            'branch_manager',
            'city',
            'address',
            'is_active',
            'created_at',
            'updated_at',
        ]


class BranchUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = [
            'branch_name',
            'country',
            'region',
            'zone',
            'branch_manager',
            'city',
            'address',
            'is_active',
        ]