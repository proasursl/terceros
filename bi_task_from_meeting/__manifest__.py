# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

{
    'name': "Create Task from Meeting | Quick Create Project task from Calendar | Convert Project Task to Meeting",
    'version': '18.0.0.0',
    'category': 'Project',
    'summary': "Odoo calendar integration with project task to scheduled meeting in Odoo calendar meetings into task scheduling from Odoo calendar to project task from meeting Sync task with scheduled meeting Manage project tasks linked to meeting",
    'description': """Create Task from Meeting integrates Odoo's Calendar and Project modules, enabling direct task creation from scheduled meetings. This module ensures efficient task management by linking meeting discussions to actionable project tasks, streamlining follow-ups, and improving team productivity. Users can generate tasks from calendar events, assign them to responsible users, and track progress within the project workflow. With real-time synchronization between meetings and tasks, it eliminates manual task creation, ensuring structured execution of meeting action points. Enhance your project planning by converting meetings into tasks effortlessly within Odoo.""",
    'author': "BROWSEINFO",
    "currency": 'EUR',
    'website': "https://www.browseinfo.com/demo-request?app=bi_task_from_meeting&version=18&edition=Community",
    'depends': ['base','calendar','project','hr_timesheet'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/task_view_wizard.xml',
        'views/calendar_event_inherit.xml',
    ],
    'license':'OPL-1',
    'installable': True,
    'auto_install': False,
    "live_test_url":'https://www.browseinfo.com/demo-request?app=bi_task_from_meeting&version=18&edition=Community',
    "images":["static/description/Banner.gif"],
}

