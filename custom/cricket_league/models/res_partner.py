from odoo import fields, models

class ResPartner(models.Model):
    _inherit = 'res.partner'
    is_sponsor = fields.Boolean(string='Is Sponsor')
    sponsored_team_id = fields.Many2one('cricket.team',string='Sponsored Team')