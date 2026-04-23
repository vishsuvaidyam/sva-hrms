import frappe
from frappe import _


@frappe.whitelist()
def get_employee_dashboard(employee=None):
    """Return attendance, leave balance, salary, assets for an employee."""
    if not employee:
        employee = frappe.db.get_value("Employee", {"user_id": frappe.session.user}, "name")
    if not employee:
        return {}

    emp = frappe.get_doc("Employee", employee)

    # Leave balance
    leave_balance = frappe.db.sql(
        """
        SELECT la.leave_type, la.total_leaves_allocated,
               COALESCE(SUM(lapp.total_leave_days), 0) AS taken
        FROM `tabLeave Allocation` la
        LEFT JOIN `tabLeave Application` lapp
            ON lapp.employee = la.employee
            AND lapp.leave_type = la.leave_type
            AND lapp.status = 'Approved'
            AND lapp.docstatus = 1
        WHERE la.employee = %s
          AND la.docstatus = 1
        GROUP BY la.leave_type, la.total_leaves_allocated
        """,
        employee,
        as_dict=True,
    )

    # Last salary slip
    last_slip = frappe.db.get_value(
        "Salary Slip",
        {"employee": employee, "docstatus": 1},
        ["name", "net_pay", "gross_pay", "start_date", "end_date"],
        order_by="start_date desc",
        as_dict=True,
    )

    # Assigned assets
    assets = frappe.get_all(
        "Asset",
        filters={"custodian": employee},
        fields=["name", "asset_name", "asset_category", "value_after_depreciation"],
    )

    # Today attendance
    today = frappe.utils.nowdate()
    today_att = frappe.db.get_value(
        "Attendance",
        {"employee": employee, "attendance_date": today},
        "status",
    )

    return {
        "employee": emp.name,
        "employee_name": emp.employee_name,
        "department": emp.department,
        "designation": emp.designation,
        "leave_balance": leave_balance,
        "last_salary_slip": last_slip,
        "assets": assets,
        "today_attendance": today_att or "Not Marked",
    }


@frappe.whitelist()
def get_headcount_summary():
    """Return headcount by department."""
    frappe.has_permission("Employee", throw=True)
    return frappe.db.sql(
        """
        SELECT department, COUNT(*) AS count, status
        FROM `tabEmployee`
        WHERE docstatus < 2
        GROUP BY department, status
        ORDER BY count DESC
        """,
        as_dict=True,
    )


@frappe.whitelist()
def get_monthly_attendance_summary(month=None):
    """Return attendance status count for a given month (YYYY-MM)."""
    frappe.has_permission("Attendance", throw=True)
    if not month:
        month = frappe.utils.nowdate()[:7]
    month_start = f"{month}-01"
    month_end = frappe.utils.get_last_day(month_start)

    return frappe.db.sql(
        """
        SELECT status, COUNT(*) AS count
        FROM `tabAttendance`
        WHERE attendance_date BETWEEN %s AND %s
          AND docstatus = 1
        GROUP BY status
        """,
        (month_start, month_end),
        as_dict=True,
    )


@frappe.whitelist()
def get_salary_slip_pdf(salary_slip):
    """Return download URL for salary slip PDF."""
    frappe.has_permission("Salary Slip", doc=salary_slip, throw=True)
    return f"/api/method/frappe.utils.print_format.download_pdf?doctype=Salary+Slip&name={salary_slip}&format=Standard"


@frappe.whitelist()
def get_employee_assets(employee):
    """Return all assets assigned to an employee."""
    frappe.has_permission("Asset", throw=True)
    return frappe.get_all(
        "Asset",
        filters={"custodian": employee},
        fields=["name", "asset_name", "asset_category", "gross_purchase_amount",
                "value_after_depreciation", "status", "purchase_date"],
    )
