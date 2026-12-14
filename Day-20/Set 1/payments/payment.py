class Payment:
    def __init__(self, payment_id, amount, status="SUCCESS"):
        self.payment_id = payment_id
        self.amount = amount
        self.status = status

    def get_details(self):
        return {
            "payment_id": self.payment_id,
            "amount": self.amount,
            "status": self.status
        }

    def get_payment_status(self):
        return f"Payment status: {self.status}"

    def is_successful(self):
        return self.status == "SUCCESS"

    def is_valid_amount(self):
        return self.amount > 0
