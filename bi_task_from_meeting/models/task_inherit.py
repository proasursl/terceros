# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models

class ProjectTaskInh(models.Model):
	_inherit = "project.task"

	event_id = fields.Many2one('calendar.event')