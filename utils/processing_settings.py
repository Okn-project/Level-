class ProcessingSettings:
    def __init__(self):
        self.new_moves_names = {}
        self.start_position = 100.00
        self.noise = 0.0
        self.rename_moves = {"automatic": False,
                             "manual": False,
                             "no_rename": True}
