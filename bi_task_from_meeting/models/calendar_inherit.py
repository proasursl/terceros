# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models

class CalendarEventInherit(models.Model):
	_inherit = 'calendar.event'

	task_ids = fields.Many2many('project.task')

	def compute_task_count(self):
		for i in self:
			i.task_count = len(self.task_ids)

	task_count = fields.Integer(string="Tasks",compute="compute_task_count")


	def task_view(self):
		action = self.env['ir.actions.actions']._for_xml_id('project.action_view_my_task')
		for i in self:
			domain = [('event_id', '=', i.task_ids.event_id.id)]
		action['domain'] = domain
		return action
