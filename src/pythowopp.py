#######################################
# IMPORTS
#######################################

import math
import os
import string
import sys

from src.stwings_with_awwows import *
from src.constants import *

# ERRORS
from src.errors.error import *
from src.errors.illegal_char import *
from src.errors.expecter_char import *
from src.errors.invalid_syntax import *
from src.errors.RTError import *

# Interpreter
from src.position import *
from src.token import *
from src.lexer import *
from src.nodes import *
from src.parser import *
from src.runtime_result import *
from src.interpreter import *


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as fiwe:
            cwode = fiwe.read()
        result, error = run(sys.argv[1], cwode)
        if error:
            print(error.as_string())
        sys.exit(0 if not error else 1)
