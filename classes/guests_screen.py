import json
from classes.abs_device import Device

class GuestsScreen(Device):
    def __init__(self, device_id, status, location, screen_id, occupied_tables=2):
        super().__init__(device_id, status, location)
        self.screen_id = screen_id
        self.occupied_tables = occupied_tables
        self.free_tables = 10 - occupied_tables
        print('GuestsScreen is created')

    def turn_on(self):
        self.status = "on"

    def turn_off(self):
        self.status = "off"

    def get_status(self):
        print(f'GuestsScreen get_status, status={self.status}')
        return self.status

    def connect(self):
        super().connect()
        return json.dumps({
            'device_id': self.device_id,
            'status': self.status,
            'location': self.location,
            'screen_id': self.screen_id,
            'occupied_tables': self.occupied_tables,
            'free_tables': self.free_tables
        })

    def show_wait_time(self):
        print('GuestsScreen is showing waiting time')

    def show_map(self):
        print('GuestsScreen is showing map')

    def show_exits(self):
        print('GuestsScreen is showing exits')

    def set_occupied_tables(self, count):
        self.occupied_tables = int(count)
        self.free_tables = 10 - self.occupied_tables

    def update_settings(self, status, location, occupied_tables):
        if status == "on":
            self.turn_on()
        elif status == "off":
            self.turn_off()

        self.location = location

        self.set_occupied_tables(occupied_tables)

        print(f'[GuestsScreen] Настройки обновлены: status={self.status}, '
              f'location={self.location}, occupied_tables={self.occupied_tables}, '
              f'free_tables={self.free_tables}')