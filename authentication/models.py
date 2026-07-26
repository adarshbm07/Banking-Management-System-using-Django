from django.db import models

class Branch(models.Model):
    BranchID = models.CharField(max_length=50, primary_key=True)
    BranchName = models.CharField(max_length=100)
    Location = models.CharField(max_length=255)
    ContactNumber = models.CharField(max_length=15)

    class Meta:
        db_table = "branch"  # Tell Django to use the existing table

class Customer(models.Model):
    CustomerID = models.CharField(max_length=50, primary_key=True)
    FirstName = models.CharField(max_length=100)
    LastName = models.CharField(max_length=100)
    Email = models.EmailField(max_length=100, blank=True, null=True)
    Phone = models.CharField(max_length=15, unique=True)

    class Meta:
        db_table = "customer"  # Ensure Django looks for 'customer' table

    def __str__(self):
        return f"{self.FirstName} {self.LastName}"
    
class Account(models.Model):
    AccountNUM = models.CharField(primary_key=True, max_length=50)
    CustomerID = models.ForeignKey(Customer, on_delete=models.CASCADE)
    BranchID = models.ForeignKey(Branch, on_delete=models.CASCADE)
    AccountType = models.CharField(max_length=20, choices=[('Savings', 'Savings'), ('Checking', 'Checking'), ('Business', 'Business')])
    Balance = models.DecimalField(max_digits=15, decimal_places=2)
    CreatedDate = models.DateField()

class Employee(models.Model):
    EmployeeID = models.CharField(primary_key=True, max_length=50)
    FirstName = models.CharField(max_length=50)
    LastName = models.CharField(max_length=50)
    Designation = models.CharField(max_length=100)
    BranchID = models.ForeignKey(Branch, on_delete=models.CASCADE)
    Salary = models.DecimalField(max_digits=15, decimal_places=2)
    HireDate = models.DateField()

class Loan(models.Model):
    LoanID = models.CharField(primary_key=True, max_length=50)
    CustomerID = models.ForeignKey("Customer", on_delete=models.CASCADE)
    BranchID = models.ForeignKey("Branch", on_delete=models.CASCADE)
    LoanType = models.CharField(max_length=50)
    LoanAmount = models.DecimalField(max_digits=15, decimal_places=2)
    InterestRate = models.DecimalField(max_digits=5, decimal_places=2)

class LoanPayment(models.Model):  # Ensure this class exists
    PaymentID = models.CharField(primary_key=True, max_length=50)
    LoanID = models.ForeignKey(Loan, on_delete=models.CASCADE)
    PaymentDate = models.DateField()
    AmountPaid = models.DecimalField(max_digits=15, decimal_places=2)

class Transaction(models.Model):
    TransactionID = models.CharField(primary_key=True, max_length=50)
    AccountNUM = models.ForeignKey('Account', on_delete=models.CASCADE)
    TransactionType = models.CharField(max_length=20, choices=[
        ('Deposit', 'Deposit'),
        ('Withdrawal', 'Withdrawal'),
        ('Transfer', 'Transfer'),
        ('Payment', 'Payment')
    ])
    Amount = models.DecimalField(max_digits=15, decimal_places=2)
    TransactionDate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Transaction {self.TransactionID} - {self.TransactionType}"

class CreditCard(models.Model):
    CardID = models.CharField(primary_key=True, max_length=50)
    CustomerID = models.ForeignKey('Customer', on_delete=models.CASCADE)
    CardNumber = models.CharField(max_length=16, unique=True)
    CardType = models.CharField(max_length=20, choices=[
        ('Rupay', 'Rupay'),
        ('Visa', 'Visa'),
        ('MasterCard', 'MasterCard'),
        ('American Express', 'American Express')
    ])
    ExpiryDate = models.DateField()
    CreditLimit = models.DecimalField(max_digits=15, decimal_places=2)

    def __str__(self):
        return f"Card {self.CardID} - {self.CardType}"

class Insurance(models.Model):
    InsuranceID = models.CharField(primary_key=True, max_length=50)
    CustomerID = models.ForeignKey('Customer', on_delete=models.CASCADE)
    PolicyType = models.CharField(max_length=20, choices=[
        ('Life', 'Life'),
        ('Health', 'Health'),
        ('Car', 'Car'),
        ('Home', 'Home')
    ])
    Premium = models.DecimalField(max_digits=15, decimal_places=2)
    StartDate = models.DateField()
    EndDate = models.DateField()

    def __str__(self):
        return f"Insurance {self.InsuranceID} - {self.PolicyType}"

class Payment(models.Model):  # Ensure this class exists
    PaymentID = models.CharField(primary_key=True, max_length=50)
    CustomerID = models.ForeignKey("Customer", on_delete=models.CASCADE)
    PaymentDate = models.DateField()
    AmountPaid = models.DecimalField(max_digits=15, decimal_places=2)

    def __str__(self):
        return f"{self.PaymentID} - {self.AmountPaid}"

class ATM(models.Model):  # Ensure this class exists
    ATMID = models.CharField(primary_key=True, max_length=50)
    BranchID = models.ForeignKey("Branch", on_delete=models.CASCADE)
    Location = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.ATMID} - {self.Location}"
    
class Audit(models.Model):  # Ensure this class exists
    AuditID = models.CharField(primary_key=True, max_length=50)
    EmployeeID = models.ForeignKey("Employee", on_delete=models.CASCADE)
    Action = models.CharField(max_length=255)
    ActionDate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.AuditID} - {self.Action}"
    
class Service(models.Model):
    ServiceID = models.CharField(primary_key=True, max_length=50)
    ServiceName = models.CharField(max_length=100)
    Description = models.TextField()

    def __str__(self):
        return self.ServiceName
    
class Depositor(models.Model):
    DepositorID = models.CharField(primary_key=True, max_length=50)
    CustomerID = models.ForeignKey('Customer', on_delete=models.CASCADE)
    AccountNUM = models.ForeignKey('Account', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.DepositorID} - {self.CustomerID}"
    
class AccountTransaction(models.Model):
    TransactionID = models.CharField(primary_key=True, max_length=50)
    AccountNUM = models.ForeignKey('Account', on_delete=models.CASCADE)
    TransactionType = models.CharField(max_length=50)
    Amount = models.DecimalField(max_digits=15, decimal_places=2)
    TransactionDate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.TransactionID} - {self.AccountNUM}"