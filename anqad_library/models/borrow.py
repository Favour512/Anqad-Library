from odoo import models, fields, api
from datetime import date

class Borrow(models.Model):
    _name = 'library.borrow'

    book_id = fields.Many2one('library.book')
    member_id = fields.Many2one('library.member')

    borrow_date = fields.Date(default=fields.Date.today)
    return_date = fields.Date()

    #computed field
    days_borrowed = fields.Integer(compute="_compute_days")

    #state workflow
    state = fields.Selection([
        ('draft', 'Draft'),
        ('borrowed', 'Borrowed'),
        ('returned', 'Returned')
    ], default='draft')

    def _compute_days(self):
        for rec in self:
            if rec.borrow_date:
                rec.days_borrowed = (date.today() - rec.borrow_date).days
            else:
                rec.days_borrowed = 0

    def action_borrow(self):
        self.state = 'borrowed'

    def action_return(self):
        self.state = 'returned'