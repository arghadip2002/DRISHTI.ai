
import sys
import traceback
from src.logger import logging


def error_message_detail(error, error_detail: sys):
    _, _, exc_tb = error_detail.exc_info()

    if exc_tb is not None:
        # An exception is already being handled.
        file_name = exc_tb.tb_frame.f_code.co_filename
        line_number = exc_tb.tb_lineno

    else:
        # CustomException was raised directly.
        stack = traceback.extract_stack()
        caller = stack[-3]

        file_name = caller.filename
        line_number = caller.lineno

    error_message = (
        f"Error occurred in Python script: [{file_name}] "
        f"line number: [{line_number}] "
        f"error message: [{str(error)}]"
    )

    return error_message


class CustomException(Exception):

    def __init__(self, error_message, error_detail=sys):
        super().__init__(error_message)

        self.error_message = error_message_detail(
            error_message,
            error_detail=error_detail
        )

    def __str__(self):
        return self.error_message


if __name__ == "__main__":
    try:
        a = 1 / 0

    except Exception as e:
        logging.info("Divided by Zero Error")
        raise CustomException(e, sys)
