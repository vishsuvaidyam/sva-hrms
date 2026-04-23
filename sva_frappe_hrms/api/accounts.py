import frappe
from frappe import _


@frappe.whitelist()
def get_financial_summary(company=None, fiscal_year=None):
    """Return high-level P&L and balance sheet numbers."""
    frappe.has_permission("GL Entry", throw=True)

    if not company:
        company = frappe.defaults.get_user_default("Company") or frappe.db.get_single_value("Global Defaults", "default_company")

    filters = {"company": company, "is_cancelled": 0}
    if fiscal_year:
        fy = frappe.get_doc("Fiscal Year", fiscal_year)
        filters["posting_date"] = ["between", [fy.year_start_date, fy.year_end_date]]

    # Total debits on Income accounts (credit-nature reversal = revenue)
    revenue = frappe.db.sql(
        """
        SELECT COALESCE(SUM(credit - debit), 0) AS amount
        FROM `tabGL Entry` gle
        JOIN `tabAccount` acc ON acc.name = gle.account
        WHERE acc.root_type = 'Income'
          AND gle.company = %s AND gle.is_cancelled = 0
        """,
        company,
        as_dict=True,
    )

    expenses = frappe.db.sql(
        """
        SELECT COALESCE(SUM(debit - credit), 0) AS amount
        FROM `tabGL Entry` gle
        JOIN `tabAccount` acc ON acc.name = gle.account
        WHERE acc.root_type = 'Expense'
          AND gle.company = %s AND gle.is_cancelled = 0
        """,
        company,
        as_dict=True,
    )

    # Payroll cost = sum of submitted salary slips net pay
    payroll_cost = frappe.db.sql(
        "SELECT COALESCE(SUM(net_pay), 0) AS amount FROM `tabSalary Slip` WHERE docstatus = 1 AND company = %s",
        company,
        as_dict=True,
    )

    # Asset net book value
    asset_value = frappe.db.sql(
        "SELECT COALESCE(SUM(value_after_depreciation), 0) AS amount FROM `tabAsset` WHERE docstatus = 1 AND company = %s",
        company,
        as_dict=True,
    )

    return {
        "revenue": revenue[0].amount if revenue else 0,
        "expenses": expenses[0].amount if expenses else 0,
        "payroll_cost": payroll_cost[0].amount if payroll_cost else 0,
        "asset_value": asset_value[0].amount if asset_value else 0,
        "net_profit": (revenue[0].amount if revenue else 0) - (expenses[0].amount if expenses else 0),
    }


@frappe.whitelist()
def get_payroll_accounting_summary(month=None):
    """Return payroll journal entries for a month."""
    frappe.has_permission("Journal Entry", throw=True)
    if not month:
        month = frappe.utils.nowdate()[:7]
    month_start = f"{month}-01"
    month_end = frappe.utils.get_last_day(month_start)

    return frappe.get_all(
        "Journal Entry",
        filters=[
            ["posting_date", ">=", month_start],
            ["posting_date", "<=", month_end],
            ["voucher_type", "in", ["Journal Entry", "Bank Entry"]],
        ],
        fields=["name", "voucher_type", "posting_date", "total_amount", "user_remark", "docstatus"],
        order_by="posting_date desc",
        limit=50,
    )


@frappe.whitelist()
def get_pf_esi_liability():
    """Return current PF and ESI payable balances."""
    frappe.has_permission("GL Entry", throw=True)
    company = frappe.defaults.get_user_default("Company") or frappe.db.get_single_value("Global Defaults", "default_company")

    result = frappe.db.sql(
        """
        SELECT gle.account, COALESCE(SUM(gle.credit - gle.debit), 0) AS balance
        FROM `tabGL Entry` gle
        JOIN `tabAccount` acc ON acc.name = gle.account
        WHERE acc.account_type IN ('Payable')
          AND (acc.name LIKE '%PF%' OR acc.name LIKE '%ESI%' OR acc.name LIKE '%Provident%')
          AND gle.company = %s
          AND gle.is_cancelled = 0
        GROUP BY gle.account
        HAVING balance > 0
        """,
        company,
        as_dict=True,
    )
    return result
