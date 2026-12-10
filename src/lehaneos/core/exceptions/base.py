class LehaneosError(Exception):
    def __init__(self, message: str, code: str)->None:
        super().__init__(message)
        self.message = message
        self.code = code

class LehaneosBusinessError(LehaneosError):
    """Business errors"""
    pass

class LehaneosTechnicalError(LehaneosError):
    """Technical / infrastructure errors (db, ssh, powershell,...) """
    pass
