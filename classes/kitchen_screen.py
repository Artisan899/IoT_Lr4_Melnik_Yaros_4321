import json
from classes.abs_device import Device

class KitchenScreen(Device):
    def __init__(self, device_id, status, location, screen_id, station, orders_queue=None):
        super().__init__(device_id, status, location)
        self.screen_id = screen_id
        self.station = station
        self.orders_queue = orders_queue if orders_queue is not None else []
        self.orders_count = len(self.orders_queue)
        print('Kitchen Screen created')

    def turn_on(self):
        self.status = "on"

    def turn_off(self):
        self.status = "off"

    def get_status(self):
        print(f'Kitchen Screen get_status, status={self.status}')
        return self.status

    def connect(self):
        super().connect()
        return json.dumps({
            'device_id': self.device_id,
            'status': self.status,
            'location': self.location,
            'screen_id': self.screen_id,
            'station': self.station,
            'orders_count': self.orders_count,
            'orders_queue': self.orders_queue
        })

    def display_orders(self):
        print('(Kitchen Screen) display_orders')

    def mark_completed(self, order_id):
        print('(Kitchen Screen) mark_completed')

    def filter_station(self, station):
        print('(Kitchen Screen) filter_station')

    def reject_order(self, order_id):
        print('(Kitchen Screen) reject_order')

    def set_station(self, station):
        self.station = station

    def set_orders_queue(self, orders_list):
        if isinstance(orders_list, str):
            self.orders_queue = [item.strip() for item in orders_list.split(',') if item.strip()]
        else:
            self.orders_queue = orders_list
        self.orders_count = len(self.orders_queue)

    def set_orders_count(self, count):
        self.orders_count = int(count)

    def update_settings(self, status, location, station, orders_queue):
        if status == "on":
            self.turn_on()
        elif status == "off":
            self.turn_off()

        self.location = location

        self.set_station(station)

        self.set_orders_queue(orders_queue)

        print(f'[KitchenScreen] Настройки обновлены: status={self.status}, '
              f'location={self.location}, station={self.station}, '
              f'orders_count={self.orders_count}, orders_queue={self.orders_queue}')