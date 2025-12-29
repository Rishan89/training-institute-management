from odoo import models, fields, api
from odoo.exceptions import UserError


class InstituteAttendanceWizard(models.TransientModel):
    _name = 'institute.attendance.wizard'
    _description = 'Attendance Wizard'

    batch_id = fields.Many2one(
        'institute.batch',
        string='Batch',
        required=True
    )

    date = fields.Date(
        string='Date',
        required=True,
        default=fields.Date.context_today
    )

    student_ids = fields.Many2many(
        'institute.student',
        string='Students'
    )

    # -----------------------------
    # Load students from batch
    # -----------------------------
    @api.onchange('batch_id')
    def _onchange_batch_id(self):
        if self.batch_id:
            self.student_ids = self.batch_id.student_ids
        else:
            self.student_ids = False

    # -----------------------------
    # Confirm attendance
    # -----------------------------
    def action_confirm(self):
        if not self.student_ids:
            raise UserError("No students found for this batch.")

        attendance = self.env['institute.attendance'].create([{
            'batch_id': self.batch_id.id,
            'date': self.date,
        }])

        for student in self.student_ids:
            self.env['institute.attendance.line'].create([{
                'attendance_id': attendance.id,
                'student_id': student.id,
                'status': "present",
            }])

        return {'type': 'ir.actions.act_window_close'}
