import re

from models.file import File
from utils.processing_settings import ProcessingSettings
from utils.re_patterns import *


class FileProcessor:
    def __init__(self, file: File, settings: ProcessingSettings):
        self.file = file
        self.odd_stations = []
        self.even_stations = []
        self.settings = settings

    def save_file(self):
        save_path = f"{self.file.path[:-3]}_format.DAT"
        with open(save_path, encoding='utf-8', mode="w") as format_file:
            format_file.write(self.file.splitted_moves_text)

    def process_file(self):
        self.file.splitted_moves_text = ""
        for move_number, move in enumerate(self.file.moves):
            stations = self.isolate_move_stations(move)
            self.split_stations(stations)
            self.odd_stations.reverse()
            new_stations = self.even_stations + self.odd_stations
            new_stations = self.recalc_stations(new_stations)
            self.renew_move_stations(move_number, move, new_stations)
            # self.renew_move_header(move_number, move)
            new_stations.clear()
            self.odd_stations.clear()
            self.even_stations.clear()
        self.create_res_text_from_moves()
        self.justify_file_lines()

    def renew_move_stations(self, move_number: int, move: str, new_stations: list):
        move_lines_to_change = move.split('\n')
        move_header, move_start_line = move_lines_to_change[0:2]
        old_schema = re.search(file_schema_pattern, move_header).group(1)
        old_start = re.search(start_z_pattern, move_start_line).group(1)
        move_header = move_header.replace(old_schema, "aBFFB")
        move_start_line = move_start_line.replace(old_start, str(self.settings.start_position))
        move_lines_to_change[2:-5] = new_stations
        move_lines_to_change[0:2] = move_header, move_start_line
        self.file.moves[move_number] = '\n'.join(move_lines_to_change)

    def split_stations(self, stations: list):
        for station_number, station in enumerate(stations):
            self.define_station_position(station_number, station)

    def define_station_position(self, station_number, station):
        # Четная станция, не перемешивать измерения
        if not (station_number % 2):
            self.even_stations.append(station)
        # Нечетная станция, перемешивать измерения
        else:
            station = self.shuffle_station(station)
            self.odd_stations.append(station)

    @staticmethod
    def shuffle_station(station: str) -> str:
        stations = station.split('\n')
        footer = stations[4]
        measures = stations[0:-1]
        names_lengs = []
        parsed_measures = []

        def parse_measure(measure):
            try:
                name = re.search(measure_name_pattern, measure).group(2)
                schema = re.search(measure_schema_pattern, measure).group(2)
                delta = re.search(measure_delta_pattern, measure).group(2)
                names_lengs.append(len(name))
                return name, schema, delta
            except AttributeError:
                raise ValueError(f"в измерение {measure} передан нечитаемый вариант, регулярка отвалилась")

        for measure in measures:
            name, schema, delta = parse_measure(measure)
            names_lengs.append(len(name))
            parsed_measures.append((name, schema, delta))

        max_len = max(names_lengs)
        m1_name, m1_schema, m1_delta = parsed_measures[0]
        m2_name, m2_schema, m2_delta = parsed_measures[1]
        m3_name, m3_schema, m3_delta = parsed_measures[2]
        m4_name, m4_schema, m4_delta = parsed_measures[3]

        m1_name = m1_name.rjust(max_len)
        m2_name = m2_name.rjust(max_len)
        m3_name = m3_name.rjust(max_len)
        m4_name = m4_name.rjust(max_len)

        new_m1 = measures[0].replace(m1_name, m2_name).replace(m1_schema, m2_schema).replace(m1_delta, m2_delta)
        new_m2 = measures[1].replace(m2_name, m1_name).replace(m2_schema, m1_schema).replace(m2_delta, m1_delta)
        new_m3 = measures[2].replace(m3_name, m4_name).replace(m3_schema, m4_schema).replace(m3_delta, m4_delta)
        new_m4 = measures[3].replace(m4_name, m3_name).replace(m4_schema, m3_schema).replace(m4_delta, m3_delta)
        return '\n'.join([new_m1, new_m2, new_m3, new_m4, footer])

    @staticmethod
    def isolate_move_stations(move: str):
        stations = move.split('\n')[2:-5]
        stations_count = len(stations)
        stations = ['\n'.join(stations[i: i + 5]) for i in range(0, stations_count, 5)]
        return stations

    def recalc_stations(self, stations: list):
        new_stations = []
        station_start = self.settings.start_position
        for station_num, station in enumerate(stations):
            station_lines = station.split('\n')
            measures = station_lines[:-1]
            z_line = station_lines[-1]
            deltas = [re.search(measure_delta_pattern, m).group(2) for m in measures]
            deltas = [round(float(delta), 5) for delta in deltas]
            z = re.search(find_station_z_pattern, z_line).group(1)

            new_z = round(station_start + (((deltas[0] - deltas[1]) + (deltas[-1] - deltas[-2])) / 2), 5)
            station_start = new_z
            new_z = str(new_z)
            new_z_line = z_line.replace(z, new_z)
            station_lines[-1] = new_z_line
            new_station = '\n'.join(station_lines)

            new_stations.append(new_station)

        return new_stations

    def create_res_text_from_moves(self):
        header = self.file.text.split('\n')[0]
        self.file.splitted_moves_text = f"{header}\n{'\n'.join(self.file.moves)}"

    def justify_file_lines(self):
        formatted_lines = []
        for line in self.file.splitted_moves_text.split("\n"):
            to_change = re.search(find_line_end_pattern, line).group(1)
            line_end = to_change[:-1].strip()
            if "Z" in line_end:
                line_end = line_end[1:].strip().rjust(14)
                line_end = f"Z   {line_end}".ljust(22) + '|'
            else:
                line_end = line_end.ljust(22) + '|'
            line = line.replace(to_change, line_end)

            formatted_lines.append(line)
        self.file.splitted_moves_text = '\n'.join(formatted_lines)
