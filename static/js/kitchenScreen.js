$(document).ready(function() {
    document.getElementById("ks_status").value = "";
    document.getElementById("ks_location").value = "";
    document.getElementById("ks_station").value = "";
    document.getElementById("ks_orders_queue").value = "";
});

function get_kitchen_screen_data() {
    $.ajax({
        type: 'GET',
        url: '/connect/kitchen_screen',
        dataType: 'json',
        contentType: 'application/json',
        success: function (response) {
            document.getElementById("ks_device_id").value = response["device_id"];
            document.getElementById("ks_screen_id").value = response["screen_id"];
            document.getElementById("ks_orders_count").value = response["orders_count"];
            document.getElementById("ks_status").value = response["status"];
            document.getElementById("ks_location").value = response["location"];
            document.getElementById("ks_station").value = response["station"];
            document.getElementById("ks_orders_queue").value = response["orders_queue"];
        }
    });
}

function send_kitchen_screen_settings() {
    var data = {
        status: document.getElementById("ks_status").value,
        location: document.getElementById("ks_location").value,
        station: document.getElementById("ks_station").value,
        orders_queue: document.getElementById("ks_orders_queue").value
    };

    $.ajax({
        type: 'POST',
        url: '/update/kitchen_screen',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify(data),
        success: function (response) {
            console.log("Настройки отправлены:", response);
            get_kitchen_screen_data();
            alert("Настройки успешно обновлены!");
        },
    });
}