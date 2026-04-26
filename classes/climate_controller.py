import json
from classes.abs_device import Device

class ClimateController(Device):
    def __init__(self, device_id, status, location, controller_id, zone,
                 current_temp=15, target_temp=18, mode="Normal"):
        super().__init__(device_id, status, location)
        self.controller_id = controller_id
        self.zone = zone
        self.current_temp = current_temp
        self.target_temp = target_temp
        self.mode = mode
        print('Climate Controller created')

    def turn_on(self):
        self.status = "on"


    def turn_off(self):
        self.status = "off"


    def get_status(self):

        return self.status

    def connect(self):
        super().connect()
        return json.dumps({
            'device_id': self.device_id,
            'status': self.status,
            'location': self.location,
            'controller_id': self.controller_id,
            'zone': self.zone,
            'current_temp': self.current_temp,
            'target_temp': self.target_temp,
            'mode': self.mode
        })

    def set_temp(self, temp):
        self.target_temp = temp


    def switch_mode(self, mode):
        self.mode = mode


    def update_settings(self, status, location, zone, target_temp, mode):
        if status == "on":
            self.turn_on()
        elif status == "off":
            self.turn_off()

        self.location = location
        self.zone = zone
        self.set_temp(int(target_temp))
        self.switch_mode(mode)

        print(f'[ClimateController] Настройки обновлены: status={self.status}, '
              f'location={self.location}, zone={self.zone}, '
              f'target_temp={self.target_temp}, mode={self.mode}')