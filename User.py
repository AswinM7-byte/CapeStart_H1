class User:
    def __init__(self, id, name, usage_dict):
        self.id = id
        self.name = name
        self.internet_usage = usage_dict
        self.total_usage = self.calculate_total()
        self.usage_track = None  # will be assigned later

    def calculate_total(self):
        return sum(self.internet_usage.values())

    def set_usage_track(self, track):
        self.usage_track = track