from odoo import api, fields, models
from odoo.exceptions import ValidationError

class CricketPlayer(models.Model):
    _name = 'cricket.player'
    _description = 'Cricket Player Model For Cricket League Module'
    _order = 'name'

    name = fields.Char(string='Player Name',required=True)
    age = fields.Integer(string='Age',required=True)
    role = fields.Selection([
        ('batsman','Batsman'),
        ('bowler','Bowler'),
        ('all_rounder','All Rounder'),
        ('wicket_keeper','Wicket Keeper'),

    ], string='Role', required=True, default='batsman')

    team_id = fields.Many2one('cricket.team',string='Team')
    performance_ids = fields.One2many('cricket.performance','player_id', string='Performances')

    total_runs = fields.Integer(compute='_compute_stats', string = 'Total Runs', store=True)
    total_matches = fields.Integer(compute='_compute_stats',string= 'Total Matches',store=True)

    @api.depends('performance_ids.runs')
    def _compute_stats(self):
        for player in self:
            player.total_runs = sum(player.performance_ids.mapped('runs'))
            player.total_matches = len(player.performance_ids)
    
    @api.constrains('age')
    def _check_age(self):
        for player in self:
            if player.age <= 14:
                raise ValidationError(
                    'Players Must By Older Than 14'
                )