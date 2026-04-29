# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _
from datetime import datetime, timedelta


class ProjectTask(models.Model):
    _inherit = 'project.task'

    meeting_id = fields.Many2one('calendar.event', string="Meeting", readonly=True)
    meeting_count = fields.Integer('Meeting ',compute='_compute_meeting')

    # count meeting
    @api.depends('meeting_id')
    def _compute_meeting(self):
        self.meeting_count = self.env['calendar.event'].search_count([('task_id','=',self.id)])

    def action_calendar_meetings_task(self):
        self.ensure_one()
        action = self.env["ir.actions.actions"]._for_xml_id("calendar.action_calendar_event")
        return action


class CalenderEvent(models.Model):
    _inherit = 'calendar.event'

    task_id = fields.Many2one('project.task', string="Task", readonly=True)
    project_id = fields.Many2one('project.project',string="Project")
    task_count = fields.Integer('Tasks', compute='_compute_task',)

    @api.model
    def default_get(self, fields):
        res = super(CalenderEvent, self).default_get(fields)
        task = self.env.context.get('active_id')
        if task:
            task_obj = self.env['project.task'].browse(task)
            task_obj.write({'meeting_id':self.id})
            res.update({'task_id':task, 'project_id':task_obj.project_id.id})
        return res

    # count task 
    @api.depends('task_id')
    def _compute_task(self):
        self.task_count = self.env['project.task'].search_count([('meeting_id','=',self.id)])
