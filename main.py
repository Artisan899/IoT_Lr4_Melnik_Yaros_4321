from flask import Flask, jsonify, render_template, request
from classes.climate_controller import ClimateController
from classes.guest_display import GuestDisplay
from classes.guests_screen import GuestsScreen
from classes.kitchen_screen import KitchenScreen

app = Flask(__name__)

climate = ClimateController(
    device_id=1, status="on", location="зал",
    controller_id=1, zone="основной зал"
)
guest_display = GuestDisplay(
    device_id=1, status="on", location="зал",
    display_id=101, table_number=1, current_order=101
)
guests_screen = GuestsScreen(
    device_id=1, status="on", location="вход",
    screen_id=201, occupied_tables=3
)
kitchen_screen = KitchenScreen(
    device_id=1, status="on", location="кухня",
    screen_id=301, station="горячий цех",
    orders_queue=["Цезарь с курицей"]
)

@app.route('/')
def admin():
    return render_template('admin.html')

# Климат Контроллер
@app.route('/climate')
def climate_page():
    return render_template('climateController.html')

@app.route('/connect/climate')
def connect_climate():
    return climate.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/update/climate', methods=['POST'])
def update_climate():
    data = request.get_json()
    climate.update_settings(
        status=data.get('status'),
        location=data.get('location'),
        zone=data.get('zone'),
        target_temp=data.get('target_temp'),
        mode=data.get('mode')
    )
    return jsonify({'status': 'ok'})


# Личный дисплей гостя
@app.route('/guest_display')
def guest_display_page():
    return render_template('guestDisplay.html')

@app.route('/connect/guest_display')
def connect_guest_display():
    return guest_display.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/update/guest_display', methods=['POST'])
def update_guest_display():
    data = request.get_json()
    guest_display.update_settings(
        status=data.get('status'),
        location=data.get('location'),
        table_number=data.get('table_number'),
        current_order=data.get('current_order'),
        waiter_called=data.get('waiter_called'),
        is_paid=data.get('is_paid')
    )
    return jsonify({'status': 'ok'})

# Общий монитор
@app.route('/guests_screen')
def guests_screen_page():
    return render_template('guestsScreen.html')

@app.route('/connect/guests_screen')
def connect_guests_screen():
    return guests_screen.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/update/guests_screen', methods=['POST'])
def update_guests_screen():
    data = request.get_json()
    guests_screen.update_settings(
        status=data.get('status'),
        location=data.get('location'),
        occupied_tables=data.get('occupied_tables')
    )
    return jsonify({'status': 'ok'})


# Монитор Кухни
@app.route('/kitchen_screen')
def kitchen_screen_page():
    return render_template('kitchenScreen.html')

@app.route('/connect/kitchen_screen')
def connect_kitchen_screen():
    return kitchen_screen.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/update/kitchen_screen', methods=['POST'])
def update_kitchen_screen():
    data = request.get_json()
    kitchen_screen.update_settings(
        status=data.get('status'),
        location=data.get('location'),
        station=data.get('station'),
        orders_queue=data.get('orders_queue')
    )
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    app.run(debug=True, port=5007)