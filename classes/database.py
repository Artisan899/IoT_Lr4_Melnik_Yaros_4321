import json

class Database:
    def __init__(self):
        self.tables = {
            "menu": [],
            "orders": [],
            "tables": [],
            "payments": [],
            "devices": [],
        }
        self.value = len(self.tables)
        print('Database created')

    def connect(self):
        self.emulate()
        return json.dumps({'tables_count': self.value, 'tables': list(self.tables.keys())})

    def emulate(self):
        self.value = len(self.tables)