
import sys
from src.core.logging_config import logging

def error_message_detail(error,error_detail:sys):
    _,_,exc_tb =error_detail.exc_info()
    file_name = exc_tb.tb_frame.f_code.co_filename
    error_message = "Error occured in python script name [{0}] line number [{1}] error messsge [{2}]".format(
        file_name,exc_tb.tb_lineno,str(error)
    )

    return error_message

    
class SupplyChainError(Exception):
    def __init__(self, error_message, error_detail: sys):
        super().__init__(error_message)
        self.error_message = error_message_detail(error_message, error_detail=error_detail)

    def __str__(self):
        return self.error_message


class DatasetError(SupplyChainError):
    """Raised when a dataset cannot be loaded."""
    pass


class DataQualityError(SupplyChainError):
    """Raised when dataset validation fails."""
    pass


class AnalysisError(SupplyChainError):
    """Raised when an analytics operation fails."""
    pass


