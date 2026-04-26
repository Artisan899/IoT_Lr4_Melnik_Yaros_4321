$(document).ready(function() {
    document.getElementById("gs_status").value = "";
    document.getElementById("gs_location").value = "";
    document.getElementById("gs_occupied_tables").value = "";
});

function get_guests_screen_data() {
    $.ajax({
        type: 'GET',
        url: '/connect/guests_screen',
        dataType: 'json',
        contentType: 'application/json',
        success: function (response) {
            document.getElementById("gs_device_id").value = response["device_id"];
            document.getElementById("gs_screen_id").value = response["screen_id"];
            document.getElementById("gs_status").value = response["status"];
            document.getElementById("gs_location").value = response["location"];
            document.getElementById("gs_occupied_tables").value = response["occupied_tables"];
            document.getElementById("gs_free_tables").value = response["free_tables"];
        }
    });
}

function send_guests_screen_settings() {
    var data = {
        status: document.getElementById("gs_status").value,
        location: document.getElementById("gs_location").value,
        occupied_tables: document.getElementById("gs_occupied_tables").value
    };

    $.ajax({
        type: 'POST',
        url: '/update/guests_screen',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify(data),
        success: function (response) {
            console.log("Настройки отправлены:", response);
            get_guests_screen_data();
            alert("Настройки успешно обновлены!");
        },
    });
}