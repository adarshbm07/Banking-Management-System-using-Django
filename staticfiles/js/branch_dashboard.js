$(document).ready(function () {
    // Attach event listeners to sidebar buttons dynamically
    $(".sidebar-buttons button").click(function () {
        let dataType = $(this).attr("id").replace("-btn", "");
        fetchBranchData(dataType);
    });
});

// Fetch Data and Display in Table
function fetchBranchData(dataType) {
    $("#data-display").html('<p style="color: blue;">Loading...</p>');

    $.ajax({
        url: `/dashboard/branch_data/${dataType}/`,
        method: "GET",
        dataType: "json",
        success: function (response) {
            if (response.error) {
                $("#data-display").html(`<p style="color:red;">${response.error}</p>`);
                return;
            }

            if (!response.length) {
                $("#data-display").html('<p style="color:red;">No data found.</p>');
                return;
            }

            displayData(response, dataType);
        },
        error: function (xhr) {
            console.error(`AJAX Error fetching ${dataType}:`, xhr.responseText);
            $("#data-display").html('<p style="color: red;">Error loading data. Please check the console.</p>');

            if (xhr.status === 403 || xhr.responseText.includes("Session expired") || xhr.responseText.includes("Login")) {
                alert("Session expired. Redirecting to login page.");
                window.location.href = "/auth/branch_login/";
            }
        }
    });
}

// Display Data in Table with Action Buttons
function displayData(data, dataType) {
    let table = `<h3>${capitalize(dataType)} Data</h3>`;
    table += `<table border="1"><thead><tr>`;
    
    Object.keys(data[0]).forEach(key => {
        table += `<th>${capitalize(key)}</th>`;
    });
    
    table += `<th>Actions</th></tr></thead><tbody>`;
    
    data.forEach(row => {
        table += `<tr>`;
        Object.values(row).forEach(value => {
            table += `<td>${value}</td>`;
        });

        let recordId = row.CustomerID || row.AccountNUM || row.LoanID || row.TransactionID || 
                       row.PaymentID || row.CardID || row.InsuranceID || row.ATMID || 
                       row.AuditID || row.ServiceID || row.DepositorID || row.EmployeeID;

        table += `<td>
            <button class="edit-btn" data-type="${dataType}" data-id="${recordId}">Edit</button>
            <button class="delete-btn" data-type="${dataType}" data-id="${recordId}">Delete</button>
        </td></tr>`;
    });

    table += `</tbody></table>`;
    $("#data-display").html(table);

    $(".edit-btn").click(function () {
        let dataType = $(this).data("type");
        let recordId = $(this).data("id");
        editRecord(dataType, recordId);
    });

    $(".delete-btn").click(function () {
        let dataType = $(this).data("type");
        let recordId = $(this).data("id");
        deleteRecord(dataType, recordId);
    });
}

// CRUD Operations (Edit & Delete)
function editRecord(dataType, recordId) {
    let newValue = prompt(`Enter new values for ${dataType} in JSON format (e.g., {"Balance": 5000}):`);
    if (!newValue) return;

    let updateData;
    try {
        updateData = JSON.parse(newValue);
    } catch (e) {
        alert("Invalid input format. Use JSON format.");
        return;
    }

    $.ajax({
        url: `/dashboard/modify/${dataType}/update/${recordId}/`,
        type: "POST",
        contentType: "application/json",
        data: JSON.stringify(updateData),
        headers: { "X-CSRFToken": getCSRFToken() },
        success: function (response) {
            alert(response.message);
            fetchBranchData(dataType);
        },
        error: function (xhr) {
            console.error("Update Error:", xhr.responseText);
            alert("Error updating record.");
        }
    });
}

function deleteRecord(dataType, recordId) {
    if (!confirm(`Are you sure you want to delete this ${dataType} record?`)) return;

    $.ajax({
        url: `/dashboard/modify/${dataType}/delete/${recordId}/`,
        type: "POST",
        headers: { "X-CSRFToken": getCSRFToken() },
        success: function (response) {
            alert(response.message);
            fetchBranchData(dataType);
        },
        error: function (xhr) {
            console.error("Delete Error:", xhr.responseText);
            alert("Error deleting record.");
        }
    });
}

// Function to fetch CSRF token dynamically
function getCSRFToken() {
    return document.cookie.split("; ").find(row => row.startsWith("csrftoken="))?.split("=")[1];
}

// Helper function to capitalize first letter of strings
function capitalize(string) {
    return string.charAt(0).toUpperCase() + string.slice(1);
}
