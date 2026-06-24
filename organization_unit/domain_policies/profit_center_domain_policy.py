# from organization_unit.common.exceptions.exceptions import (
#     BusinessValidationError
# )
# import re 
# class ProfitCenterDomainPolicy:
#     def validate_create(self, data):
#         if not data.get("legal_entity"):
#             raise BusinessValidationError("Profit center must belong to a legal entity.")

from organization_unit.common.exceptions.exceptions import BusinessValidationError

class ProfitCenterDomainPolicy:
    def validate_create(self, data):
        # ❌ ဒီစစ်ဆေးမှုကို ဖယ်ပါ
        # if not data.get("legal_entity"):
        #     raise BusinessValidationError("Profit center must belong to a legal entity.")

        # ✅ လိုအပ်တဲ့ Field တွေကိုသာ စစ်ပါ
        if not data.get('profit_center_code'):
            raise BusinessValidationError("Profit center code is required")
        if not data.get('profit_center_name'):
            raise BusinessValidationError("Profit center name is required")
        if not data.get('branch'):
            raise BusinessValidationError("Branch is required")

    def validate_update(self, data):
        # Update အတွက် စစ်ဆေးမှု
        if 'profit_center_code' in data and not data['profit_center_code']:
            raise BusinessValidationError("Profit center code cannot be empty")
        if 'profit_center_name' in data and not data['profit_center_name']:
            raise BusinessValidationError("Profit center name cannot be empty")