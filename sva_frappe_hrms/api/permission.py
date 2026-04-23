import frappe


@frappe.whitelist()
def has_app_permission():
    return True
