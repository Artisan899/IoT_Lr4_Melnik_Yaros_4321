import json
from classes.abs_device import Device

class GuestDisplay(Device):
    def __init__(self, device_id, status, location, display_id, table_number,
                 current_order=None, waiter_called=False, is_paid=False):
        super().__init__(device_id, status, location)
        self.display_id = display_id
        self.table_number = table_number
        self.current_order = current_order
        self.waiter_called = waiter_called
        self.is_paid = is_paid
        self.value = table_number
        print('Guest_Display is created')

    def turn_on(self):
        self.status = "on"

    def turn_off(self):
        self.status = "off"

    def get_status(self):
        print(f'(Guest_Display) get_status, status={self.status}')
        return self.status

    def connect(self):
        super().connect()
        return json.dumps({
            'device_id': self.device_id,
            'status': self.status,
            'location': self.location,
            'display_id': self.display_id,
            'table_number': self.table_number,
            'current_order': self.current_order,
            'waiter_called': self.waiter_called,
            'is_paid': self.is_paid
        })

    def show_menu(self):
        print('(Guest_Display) метод show_menu')

    def add_to_order(self, item_id, price):
        print('(Guest_Display) метод add_to_order')

    def call_waiter(self):
        self.waiter_called = True

    def reset_call_waiter(self):
        self.waiter_called = False

    def order_total(self, order_id):
        print('(Guest_Display) метод order_total')

    def payment_status(self, order_id):
        print('(Guest_Display) метод payment_status')

    def update_settings(self, status, location, table_number, current_order, waiter_called, is_paid):

        if status == "on":
            self.turn_on()
        elif status == "off":
            self.turn_off()

        self.location = location

        self.table_number = int(table_number)

        self.current_order = current_order if current_order else None

        if waiter_called in ("True", "true", True, "1"):
            self.call_waiter()
        else:
            self.reset_call_waiter()

        if is_paid in ("True", "true", True, "1"):
            self.is_paid = True
        else:
            self.is_paid = False

        print(f'[GuestDisplay] Настройки обновлены: status={self.status}, '
              f'location={self.location}, table_number={self.table_number}, '
              f'current_order={self.current_order}, waiter_called={self.waiter_called}, '
              f'is_paid={self.is_paid}')