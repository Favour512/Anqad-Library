from odoo import models, fields

class Member(models.Model):
    _name = 'library.member'

    name = fields.Char(required=True)
    email = fields.Char()
    phone = fields.Char()
    membership_date = fields.Date()