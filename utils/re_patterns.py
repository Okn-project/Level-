check_signature_pattern = r"For M5\|Adr"
check_schema_pattern = r".*?Start-Line.*?aHQQH"
get_moves_from_text_pattern = r"For.*?\|TO.*?Start-Line.*?End-Line(?:.*?\|){4}"
measure_name_pattern = r"(.*?\|){2}s*?\b.*?\s\b(.*?)\s"
measure_schema_pattern = r"(.*?\|){3}\b(.*?)\s"
measure_delta_pattern = r"(.*?\|){3}(\b(.*?)\s){2}"
find_station_z_pattern = r"\|Z.*?(\S*\.\S*?)\s"
find_line_end_pattern = r"(.*?\|){6}"
find_all_deltas = r"\|R[bf]\s*(\S*?)\sm"
find_moves_names = r"Start-Line\s*\S*\s*(\S*)\|"
file_schema_pattern =r"Start-Line\s*(\S*)\s"
start_z_pattern = r"Z\s*(\S*)\s"


file_name_pattern = r"(.*?\|){2}.*?\s(\S.*?\.dat)\s"
move_name_pattern = r"Start-Line\s*\S*\s*(\S*?)\|"
station_name_pattern = r"^\S*\s*(\S*)"

