import frappe
from frappe import _


@frappe.whitelist()
def get_asset_summary():
    """Return asset count grouped by category and status."""
    frappe.has_permission("Asset", throw=True)
    by_category = frappe.db.sql(
        """
        SELECT asset_category, COUNT(*) AS count,
               SUM(gross_purchase_amount) AS total_purchase,
               SUM(value_after_depreciation) AS total_current
        FROM `tabAsset`
        WHERE docstatus < 2
        GROUP BY asset_category
        ORDER BY count DESC
        """,
        as_dict=True,
    )
    by_status = frappe.db.sql(
        """
        SELECT status, COUNT(*) AS count
        FROM `tabAsset`
        WHERE docstatus < 2
        GROUP BY status
        """,
        as_dict=True,
    )
    return {"by_category": by_category, "by_status": by_status}


@frappe.whitelist()
def assign_asset(asset, employee, department=None):
    """Assign an asset to an employee."""
    frappe.has_permission("Asset", ptype="write", throw=True)
    doc = frappe.get_doc("Asset", asset)
    doc.custodian = employee
    if department:
        doc.custodian_department = department
    doc.save(ignore_permissions=False)
    frappe.db.commit()
    return {"success": True, "asset": asset, "employee": employee}


@frappe.whitelist()
def return_asset(asset, condition_note=None):
    """Remove custodian from asset (return to pool)."""
    frappe.has_permission("Asset", ptype="write", throw=True)
    doc = frappe.get_doc("Asset", asset)
    doc.custodian = None
    doc.custodian_department = None
    if condition_note:
        frappe.db.set_value("Asset", asset, "notes", condition_note)
    doc.save(ignore_permissions=False)
    frappe.db.commit()
    return {"success": True}


@frappe.whitelist()
def get_depreciation_schedule(asset):
    """Return depreciation schedule for an asset."""
    frappe.has_permission("Asset", throw=True)
    return frappe.get_all(
        "Depreciation Schedule",
        filters={"parent": asset},
        fields=["schedule_date", "depreciation_amount", "accumulated_depreciation_amount", "journal_entry"],
        order_by="schedule_date asc",
    )


@frappe.whitelist()
def get_assets_due_maintenance():
    """Return assets with maintenance due in next 30 days."""
    frappe.has_permission("Asset Maintenance", throw=True)
    today = frappe.utils.nowdate()
    future = frappe.utils.add_days(today, 30)
    return frappe.db.sql(
        """
        SELECT am.asset_name, aml.maintenance_type, aml.next_due_date, aml.assign_to_name
        FROM `tabAsset Maintenance` am
        JOIN `tabAsset Maintenance Task` aml ON aml.parent = am.name
        WHERE aml.next_due_date BETWEEN %s AND %s
          AND am.docstatus = 1
        ORDER BY aml.next_due_date ASC
        """,
        (today, future),
        as_dict=True,
    )
