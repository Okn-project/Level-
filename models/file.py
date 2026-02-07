from utils.re_patterns import check_signature_pattern, check_schema_pattern
import re


class File:
    def __new__(cls, text: str, path: str, moves: list, deltas: list, names: list):
        if cls.validate_file(text, moves):
            return super().__new__(cls)

    def __init__(self, text: str, path: str, moves: list, deltas: list, names: list):
        self.text = text
        self.path = path
        self.moves = moves
        self.splitted_moves_text = ''
        self.deltas = deltas
        self.moves_names = names
        self.max_delta = self.calc_max_delta(self.deltas)

    def __len__(self):
        return len(self.moves)

    def __getitem__(self, item):
        return self.moves[item]

    def __str__(self):
        properties = f"""количество ходов в файле: {len(self)}
имена ходов в файле:\n{";\n".join(self.moves_names)}
максимальное приращение в файле: {self.max_delta}
"""
        return properties

    @staticmethod
    def validate_file(text: str, moves: list) -> bool:
        signature_string = text.split('\n')[0]
        schema_string = text.split('\n')[1]
        return all(
            [re.match(check_signature_pattern, signature_string),
             re.match(check_schema_pattern, schema_string),
             len(moves)
             ])

    @staticmethod
    def calc_max_delta(deltas: list):
        return max([float(delta) for delta in deltas])
