# -- coding: utf-8 --
##############################################################################
#
# Odoo, Open Source Management Solution
# Copyright (C) 2025 ZestyBeanz Technologies(<http://www.zbeanztech.com>)
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program. If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################



{
	'name': 'Training_Institute_Management_System',
	'version': '19.0.0.0',
	'summary': 'Basic management of students, courses, and batches',
	'description': """ Training Institute Management System
====================================

This module provides basic features to manage a training institute, including:
- Student registration
- Course management
- Batch allocation
- Attendance tracking
- Fee management
- certificate generation

It is intended as a foundational module for learning and extending institute
management functionality in Odoo.
	""",
	'category':'Education',
	'author': 'Rishan M',
	'website': 'www.zbeanztech.com',
	"license": "LGPL-3",
	'depends': ['base', 'mail', 'sale'],
	'data': [
        'security/security.xml',
		'security/ir.model.access.csv',
        'data/sequence.xml',
        'reports/report.xml',
        'reports/certificate_template.xml',
        'wizard/attendance_views.xml',
		'views/student_views.xml',
		'views/course_views.xml',
		'views/batch_views.xml',
		'views/attendance_views.xml',
		'views/fee_views.xml',
		
	],
		
	'test': [],
	'demo': [],
	'installable': True,
	'auto_install': False,
	'application': False,
}

# Manifest order

# Security
# Data
# Reports
# Wizard
# Views

