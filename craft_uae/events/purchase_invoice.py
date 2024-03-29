import frappe

def before_save(doc, method):
    print("***************purchase invoice**********")
    if doc.total_taxes_and_charges:
        doc.recoverable_standard_rated_expenses = doc.total_taxes_and_charges * doc.conversion_rate
