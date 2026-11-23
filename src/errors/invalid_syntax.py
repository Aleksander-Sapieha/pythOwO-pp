from src.errors.error import *

class InvalidSyntaxError(Error):
    def __init__(self, pos_start, pos_end, details=""):
        super().__init__(
            pos_start, pos_end, "OwO, what's this? Invawid Syntax? Oh nyo! ", details
        )