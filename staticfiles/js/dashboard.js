document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll(".customer-data-button").forEach(button => {
        button.addEventListener("click", function () {
            let dataType = this.getAttribute("data-type");
            loadData(dataType);
        });
    });
});

function loadData(dataType) {
    $('#data-display').html('<p style="color: blue;">Loading...</p>');

    $.ajax({
        url: `/dashboard/customer_data/${dataType}/`,  // Ensure this matches the correct URL pattern
        type: 'GET',
        dataType: 'json',
        success: function(response) {
            console.log("Data received for", dataType, ":", response); // Debugging log

            if (!response || response.error) {
                $('#data-display').html('<p style="color: red;">' + (response.error || 'No data found.') + '</p>');
                return;
            }

            if (response.data.length === 0) {
                $('#data-display').html('<p style="color: red;">No data found.</p>');
                return;
            }

            let tableHtml = '<table border="1"><tr>';
            Object.keys(response.data[0]).forEach(key => {
                tableHtml += `<th>${key}</th>`;
            });
            tableHtml += '</tr>';

            response.data.forEach(item => {
                tableHtml += '<tr>';
                Object.values(item).forEach(value => {
                    tableHtml += `<td>${value}</td>`;
                });
                tableHtml += '</tr>';
            });

            tableHtml += '</table>';
            $('#data-display').html(tableHtml);
        },
        error: function(xhr, status, error) {
            console.error("AJAX Error:", error);
            console.error("Response Text:", xhr.responseText); // Debugging log
            $('#data-display').html('<p style="color: red;">No data for this user.</p>');
        }
    });
}
