from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.db import connection
from authentication.models import (
    Branch, Customer, Account, Employee, Loan, Transaction, 
    Insurance, LoanPayment, Payment, CreditCard, ATM, Audit, 
    Service, Depositor, AccountTransaction
)
import json
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import logout



# Branch Dashboard
def branch_dashboard(request):
    branch_id = request.session.get("branch_id")  # ✅ Ensure session is set

    if not branch_id:
        messages.error(request, "Session expired. Please log in again.")
        return redirect("branch_login")  # ✅ Redirects to the correct login page

    try:
        branch = Branch.objects.get(BranchID=branch_id)
        menu_items = [
            "customer", "account", "transaction", "loan", "insurance",
            "loan_payment", "payment", "credit_card", "atm", "audit",
            "service", "depositor", "account_transaction", "employee"
        ]

        return render(request, "dashboard/branch_dashboard.html", {
            "branch": branch,
            "menu_items": menu_items,  # ✅ Pass correct menu items
        })

    except Branch.DoesNotExist:
        messages.error(request, "Branch not found.")
        return redirect("branch_login")
    
        

# Fetch branch-specific data for dashboard buttons
@login_required  # Ensure user is authenticated
def branch_data(request, data_type):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Unauthorized access. Please log in again."}, status=401)

    # Check if branch_id exists in session
    branch_id = request.session.get("branch_id")
    if not branch_id:
        return JsonResponse({"error": "Session expired. Please log in again."}, status=403)

    # Define model mapping for tables
    model_mapping = {
        "customer": Customer.objects.filter(CustomerID__in=Account.objects.filter(BranchID=branch_id).values_list("CustomerID", flat=True)),
        "account": Account.objects.filter(BranchID=branch_id),
        "loan": Loan.objects.filter(BranchID=branch_id),
        "transaction": Transaction.objects.filter(AccountNUM__in=Account.objects.filter(BranchID=branch_id).values_list("AccountNUM", flat=True)),
        "insurance": Insurance.objects.filter(CustomerID__in=Account.objects.filter(BranchID=branch_id).values_list("CustomerID", flat=True)),
        "loan_payment": LoanPayment.objects.filter(LoanID__in=Loan.objects.filter(BranchID=branch_id).values_list("LoanID", flat=True)),
        "payment": Payment.objects.filter(CustomerID__in=Account.objects.filter(BranchID=branch_id).values_list("CustomerID", flat=True)),
        "credit_card": CreditCard.objects.filter(CustomerID__in=Account.objects.filter(BranchID=branch_id).values_list("CustomerID", flat=True)),
        "atm": ATM.objects.filter(BranchID=branch_id),
        "audit": Audit.objects.filter(EmployeeID__in=Employee.objects.filter(BranchID=branch_id).values_list("EmployeeID", flat=True)),
        "service": Service.objects.all(),
        "depositor": Depositor.objects.filter(AccountNUM__in=Account.objects.filter(BranchID=branch_id).values_list("AccountNUM", flat=True)),
        "account_transaction": AccountTransaction.objects.filter(AccountNUM__in=Account.objects.filter(BranchID=branch_id).values_list("AccountNUM", flat=True)),
        "employee": Employee.objects.filter(BranchID=branch_id),
    }

    if data_type not in model_mapping:
        return JsonResponse({"error": f"Invalid data type: {data_type}"}, status=400)

    data = list(model_mapping[data_type].values())

    if not data:
        return JsonResponse({"error": f"No {data_type} data found for this branch."}, status=404)

    return JsonResponse(data, safe=False)


# CRUD Operations (Create, Update, Delete)
@csrf_exempt  # Required for handling POST requests without CSRF token (Use with caution)
def modify_data(request, data_type, action, record_id=None):
    try:
        model_mapping = {
            "customer": Customer,
            "account": Account,
            "transaction": Transaction,
            "loan": Loan,
            "loan_payment": LoanPayment,
            "insurance": Insurance,
            "payment": Payment,
            "credit_card": CreditCard,
            "atm": ATM,
            "audit": Audit,
            "service": Service,
            "depositor": Depositor,
            "account_transaction": AccountTransaction,
            "employee": Employee,
        }

        model = model_mapping.get(data_type)
        if not model:
            return JsonResponse({"error": "Invalid data type"}, status=400)

        if request.method == "POST":
            data = json.loads(request.body.decode("utf-8"))

            if action == "delete" and record_id:
                obj = get_object_or_404(model, pk=record_id)
                obj.delete()
                return JsonResponse({"message": f"{data_type} deleted successfully."})

            elif action == "update" and record_id:
                obj = get_object_or_404(model, pk=record_id)
                for key, value in data.items():
                    setattr(obj, key, value)
                obj.save()
                return JsonResponse({"message": f"{data_type} updated successfully."})

            elif action == "create":
                obj = model.objects.create(**data)
                return JsonResponse({"message": f"{data_type} added successfully.", "id": obj.pk})

        return JsonResponse({"error": "Invalid action or method"}, status=400)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

def fetch_branch_data(request, data_type):
    data_mapping = {
        "customer": Customer.objects.all().values(),
        "account": Account.objects.all().values(),
        "loan": Loan.objects.all().values(),
        "transaction": Transaction.objects.all().values(),
        "payment": Payment.objects.all().values(),
        "credit_card": CreditCard.objects.all().values(),
        "insurance": Insurance.objects.all().values(),
        "employee": Employee.objects.all().values(),
        "audit": Audit.objects.all().values(),
        "service": Service.objects.all().values(),
        "atm": ATM.objects.all().values(),
        "depositor": Depositor.objects.all().values(),
        "account_transaction": AccountTransaction.objects.all().values(),
    }

    if data_type in data_mapping:
        return JsonResponse(list(data_mapping[data_type]), safe=False)

    return JsonResponse({"error": "Invalid data type requested."}, status=400)

@csrf_exempt
def modify_record(request, data_type, action, record_id):
    model_mapping = {
        "customer": Customer,
        "account": Account,
        "loan": Loan,
        "transaction": Transaction,
        "payment": Payment,
        "credit_card": CreditCard,
        "insurance": Insurance,
        "employee": Employee,
        "audit": Audit,
        "service": Service,
        "atm": ATM,
        "depositor": Depositor,
        "account_transaction": AccountTransaction,
    }

    if data_type not in model_mapping:
        return JsonResponse({"error": "Invalid data type"}, status=400)

    model = model_mapping[data_type]
    try:
        record = model.objects.get(pk=record_id)
    except model.DoesNotExist:
        return JsonResponse({"error": "Record not found"}, status=404)

    if action == "update" and request.method == "POST":
        data = json.loads(request.body)
        for key, value in data.items():
            setattr(record, key, value)
        record.save()
        return JsonResponse({"message": "Record updated successfully."})

    elif action == "delete":
        record.delete()
        return JsonResponse({"message": "Record deleted successfully."})

    return JsonResponse({"error": "Invalid request"}, status=400)

@login_required
def branch_logout(request):
    logout(request)
    request.session.flush()  # Clear session data
    return redirect("branch_login")






# Customer Dashboard
def customer_dashboard(request):
    customer_id = request.session.get('customer_id')  # Fetch customer from session
    if not customer_id:
        return redirect('customer_login')  # Redirect if not logged in

    with connection.cursor() as cursor:
        cursor.execute("SELECT CustomerID, FirstName, LastName, Email, Phone FROM Customer WHERE CustomerID = %s", [customer_id])
        customer = cursor.fetchone()

    if not customer:
        return redirect('customer_login')  # Redirect if customer not found

    # Ensure customer data is converted into a dictionary format
    customer_data = {
        "CustomerID": customer[0],
        "FirstName": customer[1],
        "LastName": customer[2],
        "Email": customer[3] if customer[3] else "Not Available",
        "Phone": customer[4]
    }

    return render(request, "dashboard/customer_dashboard.html", {"customer": customer_data})

def customer_data(request, data_type):
    customer_id = request.session.get('customer_id')  # Ensure customer is logged in
    if not customer_id:
        return JsonResponse({'error': 'Unauthorized access'}, status=403)

    data = []
    with connection.cursor() as cursor:
        try:
            if data_type == 'account':
                cursor.execute("SELECT * FROM Account WHERE CustomerID = %s", [customer_id])
            elif data_type == 'transaction':
                cursor.execute("SELECT * FROM Transaction WHERE AccountNUM IN (SELECT AccountNUM FROM Account WHERE CustomerID = %s)", [customer_id])
            elif data_type == 'loan':
                cursor.execute("SELECT * FROM Loan WHERE CustomerID = %s", [customer_id])
            elif data_type == 'insurance':
                cursor.execute("SELECT * FROM Insurance WHERE CustomerID = %s", [customer_id])
            elif data_type == 'loan_payment':
                cursor.execute("SELECT * FROM Loan_payment WHERE LoanID IN (SELECT LoanID FROM Loan WHERE CustomerID = %s)", [customer_id])
            elif data_type == 'payment':
                cursor.execute("SELECT * FROM Payment WHERE CustomerID = %s", [customer_id])
            elif data_type == 'credit_card':
                cursor.execute("SELECT * FROM Credit_card WHERE CustomerID = %s", [customer_id])
            elif data_type == 'atm':
                cursor.execute("SELECT * FROM ATM")
            elif data_type == 'audit':
                cursor.execute("SELECT * FROM Audit")
            elif data_type == 'service':
                cursor.execute("SELECT * FROM Service")
            elif data_type == 'depositor':
                cursor.execute("SELECT * FROM Depositor WHERE CustomerID = %s", [customer_id])
            elif data_type == 'account_transaction':
                cursor.execute("SELECT * FROM Account_transaction WHERE AccountNUM IN (SELECT AccountNUM FROM Account WHERE CustomerID = %s)", [customer_id])
            else:
                return JsonResponse({'error': 'Invalid data type'}, status=400)

            # Fetch column names
            columns = [col[0] for col in cursor.description]
            data = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    if not data:
        return JsonResponse({'error': 'No data found'}, status=404)

    return JsonResponse({'data': data}, safe=False)
