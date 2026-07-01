from odoo import models, fields

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    group_cricket_advanced_stats = fields.Boolean(
        "Track Bowling & Fielding Stats",
        implied_group='cricket_league.group_cricket_advanced_stats',
    )