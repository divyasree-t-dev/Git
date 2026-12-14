def validate_refund(payment, refund_amount):
    """
    Validate refund eligibility and amount.

    Checks payment existence, payment status,
    refund amount type and refund limit.
    """
    if payment is None:
        raise ValueError("Payment does not exist")

    if payment.status != "SUCCESS":
        raise ValueError("Only successful payments can be refunded")

    if not isinstance(refund_amount, (int, float)) or isinstance(refund_amount, bool):
        raise ValueError("Refund amount must be numeric")

    if refund_amount <= 0:
        raise ValueError("Refund amount must be positive")

    if refund_amount > payment.amount:
        raise ValueError("Refund amount exceeds payment amount")

    return True


def get_refund_status():
    return "Refund validation completed successfully"
