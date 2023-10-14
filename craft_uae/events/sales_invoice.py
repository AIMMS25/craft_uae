import frappe

def before_save(doc, method):
    print("***************invoice**********")
    if doc.customer_address:
        emirate = frappe.db.get_value("Address", doc.customer_address, "emirate")
        if emirate:
            doc.db_set("vat_emirate", emirate)