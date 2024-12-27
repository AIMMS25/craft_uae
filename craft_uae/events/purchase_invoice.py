import frappe

def before_save(doc, method):
    if doc.total_taxes_and_charges and doc.taxes:
        uae_vat_settings_accounts = frappe.get_all("UAE VAT Account", filters={"parent": doc.company}, fields=["account"],pluck="account")
        amount = sum(i.base_tax_amount for i in doc.taxes if i.account_head in uae_vat_settings_accounts)
        doc.recoverable_standard_rated_expenses = amount

