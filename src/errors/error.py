import src.stwings_with_awwows as stwing_with_awwows

class Error:
    def __init__(self, pos_start, pos_end, error_name, details):
        self.pos_start = pos_start
        self.pos_end = pos_end
        self.error_name = error_name
        self.details = details

    def as_string(self):
        result = f"{self.error_name}: {self.details}\n"
        result += f"File {self.pos_start.fn}, line {self.pos_start.ln + 1}"
        result += "\n\n" + stwing_with_awwows(
            self.pos_start.ftxt, self.pos_start, self.pos_end
        )
        return result