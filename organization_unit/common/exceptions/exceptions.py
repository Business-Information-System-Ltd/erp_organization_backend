

class BusinessValidationError(Exception):
    """Business rule validation error"""
    def __init__(self, message, code=None, fields=None):
        self.message = message
        self.code = code
        self.fields = fields or {}
        super().__init__(message)


class PermissionDeniedError(Exception):
    """Permission denied error"""
    def __init__(self, message, code=None):
        self.message = message
        self.code = code
        super().__init__(message)


class NotFoundError(Exception):
    """Resource not found error"""
    def __init__(self, message, code=None):
        self.message = message
        self.code = code
        super().__init__(message)


class ConcurrencyError(Exception):
    """Concurrency conflict error"""
    def __init__(self, message, code=None):
        self.message = message
        self.code = code
        super().__init__(message)