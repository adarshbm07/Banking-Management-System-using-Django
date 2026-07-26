from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Customer, Branch
from django.db.models import Q
from django.db import connection
from django.http import JsonResponse
from .models import Customer, Account, Transaction, Employee, Loan, Insurance, LoanPayment, Payment, CreditCard, ATM, Audit, Service, Depositor, AccountTransaction
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout, login, authenticate
from django.views.decorators.csrf import csrf_exempt
import json



def branch_login(request):
    if request.method == "POST":
        branch_name = request.POST["BranchName"]
        branch_id = request.POST["BranchID"]

        try:
            branch = Branch.objects.get(BranchName=branch_name, BranchID=branch_id)
            request.session["branch_id"] = branch.BranchID  # ✅ Set session
            request.session.modified = True  # ✅ Force session save
            return redirect("branch_dashboard")  # ✅ Redirect correctly
        except Branch.DoesNotExist:
            messages.error(request, "Invalid Branch Name or Branch ID")

    return render(request, "authentication/branch_login.html")

#@login_required
def branch_dashboard(request):
    branch_id = request.session.get("branch_id")  # ✅ Retrieve session

    if not branch_id:
        messages.error(request, "Session expired. Please log in again.")
        return redirect("branch_login")  # ✅ Correct redirect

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


def branch_data(request, data_type):
    branch_id = request.session.get("branch_id")  # Fetch Branch ID from session
    if not branch_id:
        return JsonResponse({'error': 'Branch session expired. Please log in again.'}, status=403)

    data = []

    # Fetch appropriate data based on the type
    if data_type == 'customer':
        data = Customer.objects.filter(account__BranchID=branch_id).distinct().values()
    elif data_type == 'account':
        data = Account.objects.filter(BranchID=branch_id).values()
    elif data_type == 'transaction':
        data = Transaction.objects.filter(AccountNUM__in=Account.objects.filter(BranchID=branch_id).values_list('AccountNUM', flat=True)).values()
    elif data_type == 'loan':
        data = Loan.objects.filter(BranchID=branch_id).values()
    elif data_type == 'insurance':
        data = Insurance.objects.filter(CustomerID__in=Customer.objects.filter(account__BranchID=branch_id).values_list('CustomerID', flat=True)).values()
    elif data_type == 'loan_payment':
        data = LoanPayment.objects.filter(LoanID__in=Loan.objects.filter(BranchID=branch_id).values_list('LoanID', flat=True)).values()
    elif data_type == 'payment':
        data = Payment.objects.filter(CustomerID__in=Customer.objects.filter(account__BranchID=branch_id).values_list('CustomerID', flat=True)).values()
    elif data_type == 'credit_card':
        data = CreditCard.objects.filter(CustomerID__in=Customer.objects.filter(account__BranchID=branch_id).values_list('CustomerID', flat=True)).values()
    elif data_type == 'atm':
        data = ATM.objects.filter(BranchID=branch_id).values()
    elif data_type == 'audit':
        data = Audit.objects.filter(EmployeeID__in=Employee.objects.filter(BranchID=branch_id).values_list('EmployeeID', flat=True)).values()
    elif data_type == 'service':
        data = Service.objects.all().values()
    elif data_type == 'depositor':
        data = Depositor.objects.filter(AccountNUM__in=Account.objects.filter(BranchID=branch_id).values_list('AccountNUM', flat=True)).values()
    elif data_type == 'account_transaction':
        data = AccountTransaction.objects.filter(AccountNUM__in=Account.objects.filter(BranchID=branch_id).values_list('AccountNUM', flat=True)).values()
    elif data_type == 'employee':
        data = Employee.objects.filter(BranchID=branch_id).values()

    return JsonResponse(list(data), safe=False) if data else JsonResponse({'error': 'No data found'}, status=404)


@csrf_exempt
def modify_data(request, data_type, action, record_id=None):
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

    return JsonResponse({"error": "Invalid request"}, status=400)


def customer_login(request):
    if request.method == "POST":
        customer_id = request.POST.get("CustomerID").strip()
        phone = request.POST.get("Phone").strip()

        try:
            print(f"Checking credentials - ID: {customer_id}, Phone: {phone}")

            # Ensure query checks against correct table
            customer = Customer.objects.get(CustomerID=customer_id, Phone=phone)
            print(f"Customer found: {customer.CustomerID}")

            # Store customer data in session
            request.session["customer_id"] = customer.CustomerID
            request.session["customer_name"] = f"{customer.FirstName} {customer.LastName}"

            messages.success(request, "Login successful!")
            return redirect("customer_dashboard")  

        except Customer.DoesNotExist:
            print("Invalid login attempt.")
            messages.error(request, "Invalid Customer ID or Phone Number. Please try again.")

    return render(request, "authentication/customer_login.html")


def customer_dashboard(request):
    try:
        customer_id = request.session.get("customer_id")  # Ensure session stores CustomerID
        customer = get_object_or_404(Customer, CustomerID=customer_id)

        return render(request, "authentication/customer_dashboard.html", {
            "customer": customer
        })

    except Exception as e:
        print("Error loading data:", e)  # Debugging message in terminal
        return render(request, "authentication/customer_dashboard.html", {
            "customer": None,
            "error": "Error loading data. Please try again."
        })
    

def customer_data(request, data_type):
    customer_id = request.user.username  # Assuming CustomerID is used as username
    data = []

    if data_type == 'account':
        data = Account.objects.filter(CustomerID=customer_id).values()
    elif data_type == 'transaction':
        data = Transaction.objects.filter(AccountNUM__in=Account.objects.filter(CustomerID=customer_id).values_list('AccountNUM', flat=True)).values()
    elif data_type == 'loan':
        data = Loan.objects.filter(CustomerID=customer_id).values()
    elif data_type == 'insurance':
        data = Insurance.objects.filter(CustomerID=customer_id).values()
    elif data_type == 'loan_payment':
        data = LoanPayment.objects.filter(LoanID__in=Loan.objects.filter(CustomerID=customer_id).values_list('LoanID', flat=True)).values()
    elif data_type == 'payment':
        data = Payment.objects.filter(CustomerID=customer_id).values()
    elif data_type == 'credit_card':
        data = CreditCard.objects.filter(CustomerID=customer_id).values()
    elif data_type == 'atm':
        data = ATM.objects.all().values()
    elif data_type == 'audit':
        data = Audit.objects.filter(EmployeeID__in=Customer.objects.filter(CustomerID=customer_id).values_list('CustomerID', flat=True)).values()
    elif data_type == 'service':
        data = Service.objects.all().values()
    elif data_type == 'depositor':
        data = Depositor.objects.filter(CustomerID=customer_id).values()
    elif data_type == 'account_transaction':
        data = AccountTransaction.objects.filter(AccountNUM__in=Account.objects.filter(CustomerID=customer_id).values_list('AccountNUM', flat=True)).values()

    if data:
        return JsonResponse(list(data), safe=False)
    else:
        return JsonResponse({'error': 'No data found'}, status=404)


def logout_view(request):
    request.session.flush() 
    return redirect('customer_login')

def customer_logout(request):
    logout(request)  # Logs out the user
    request.session.flush()  # Clears session data
    return redirect('customer_login') 

@login_required
def branch_logout(request):
    logout(request)
    request.session.flush()  # Clear session data
    return redirect("branch_login")

def check_session(request):
    if not request.user.is_authenticated:
        return JsonResponse({"logged_in": False, "redirect_url": "/branch_login/"})
    return JsonResponse({"logged_in": True})