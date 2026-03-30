from odoo import models, fields

class Book(models.Model):
    _name = 'library.book'

    title = fields.Char(required=True)
    author = fields.Char()
    isbn = fields.Char()
    genre = fields.Char()
    available = fields.Boolean(default=True)