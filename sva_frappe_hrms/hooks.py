app_name = "sva_frappe_hrms"
app_title = "Sva Frappe Hrms"
app_publisher = "vishwajeet thakur"
app_description = "sva"
app_email = "vish.suvaidyam@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

add_to_apps_screen = [
	{
		"name": "sva_frappe_hrms",
		"logo": "/assets/sva_frappe_hrms/logo.png",
		"title": "SVA HRMS",
		"route": "/sva_hrms",
		"has_permission": "sva_frappe_hrms.api.permission.has_app_permission"
	}
]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/sva_frappe_hrms/css/sva_frappe_hrms.css"
# app_include_js = "/assets/sva_frappe_hrms/js/sva_frappe_hrms.js"

# include js, css files in header of web template
# web_include_css = "/assets/sva_frappe_hrms/css/sva_frappe_hrms.css"
# web_include_js = "/assets/sva_frappe_hrms/js/sva_frappe_hrms.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "sva_frappe_hrms/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "sva_frappe_hrms/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "sva_frappe_hrms.utils.jinja_methods",
# 	"filters": "sva_frappe_hrms.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "sva_frappe_hrms.install.before_install"
# after_install = "sva_frappe_hrms.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "sva_frappe_hrms.uninstall.before_uninstall"
# after_uninstall = "sva_frappe_hrms.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "sva_frappe_hrms.utils.before_app_install"
# after_app_install = "sva_frappe_hrms.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "sva_frappe_hrms.utils.before_app_uninstall"
# after_app_uninstall = "sva_frappe_hrms.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "sva_frappe_hrms.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"sva_frappe_hrms.tasks.all"
# 	],
# 	"daily": [
# 		"sva_frappe_hrms.tasks.daily"
# 	],
# 	"hourly": [
# 		"sva_frappe_hrms.tasks.hourly"
# 	],
# 	"weekly": [
# 		"sva_frappe_hrms.tasks.weekly"
# 	],
# 	"monthly": [
# 		"sva_frappe_hrms.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "sva_frappe_hrms.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "sva_frappe_hrms.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "sva_frappe_hrms.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["sva_frappe_hrms.utils.before_request"]
# after_request = ["sva_frappe_hrms.utils.after_request"]

# Job Events
# ----------
# before_job = ["sva_frappe_hrms.utils.before_job"]
# after_job = ["sva_frappe_hrms.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"sva_frappe_hrms.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


website_route_rules = [{'from_route': '/frontend/<path:app_path>', 'to_route': 'frontend'}, {'from_route': '/frontend/<path:app_path>', 'to_route': 'frontend'}, {'from_route': '/sva_hrms/<path:app_path>', 'to_route': 'sva_hrms'},]