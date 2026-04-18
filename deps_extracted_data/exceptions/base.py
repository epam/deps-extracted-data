__all__ = ["BaseExtractedDataException", "IllegalArgument"]


class BaseExtractedDataException(Exception):
    code = "extracted_data_exception"


class IllegalArgument(BaseExtractedDataException):
    code = "illegal_argument"
