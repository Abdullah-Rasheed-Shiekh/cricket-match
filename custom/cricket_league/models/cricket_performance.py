from odoo import api, fields, models
from odoo.exceptions import ValidationError

class CricketPerformance(models.Model):
    _name = 'cricket.performance'
    _inherit = 'cricket.stat.mixin'
    _description = 'Cricket Match Performance'
    _order = 'match_id, runs desc'

    player_id = fields.Many2one('cricket.player',string='Player',required=True)
    match_id = fields.Many2one('cricket.match',string='Match',required=True, ondelete='cascade')
    team_id = fields.Many2one('cricket.team',string='Team',related='player_id.team_id',store=True, readonly=True)
    player_role = fields.Selection(related='player_id.role', string='Role', store=True, readonly=True)
    internal_notes = fields.Text(groups='cricket_league.group_cricket_manager')

    _sql_constraints = [
        ('unique_player_per_match','unique(player_id,match_id)', 'This player already has a performance record for this match')
    ]

    @api.constrains('player_id','match_id')
    def _check_player_belongs_to_a_team_in_match(self):
        for perf in self:
            if perf.player_id.team_id not in (perf.match_id.team_alpha_id,perf.match_id.team_bravo_id):
                raise ValidationError("Player does not belong to either team playing")