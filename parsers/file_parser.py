import re
from utils.re_patterns import *


class FileParser:
    @staticmethod
    def parse_moves(text: str) -> list:
        moves = re.findall(get_moves_from_text_pattern, '\n'.join(text.split('\n')[1:]), re.DOTALL)
        return moves

    @staticmethod
    def parse_deltas(text: str) -> list:
        return re.findall(find_all_deltas, text)

    @staticmethod
    def parse_names(text: str) -> list:
        return re.findall(find_moves_names, text)

