from src.errors.error import *

class ExpectedCharError(Error):
    def __init__(self, pos_start, pos_end, details):
        super().__init__(
            pos_start, pos_end, "OwO, what's this? Expected Chawacter? Oh nyo! ", details
        )