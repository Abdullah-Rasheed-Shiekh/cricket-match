from odoo import api, fields, models
from odoo.exceptions import ValidationError


class CricketPlayer(models.Model):
    _name = 'cricket.player'
    _description = 'Cricket Player Model For Cricket League Module'
    _order = 'name'

    name = fields.Char(string='Player Name', required=True)
    image = fields.Binary(string='Photo', attachment=True)
    age = fields.Integer(string='Age', required=True)
    role = fields.Selection([
        ('batsman', 'Batsman'),
        ('bowler', 'Bowler'),
        ('all_rounder', 'All Rounder'),
        ('wicket_keeper', 'Wicket Keeper'),
    ], string='Role', required=True, default='batsman')

    team_id = fields.Many2one('cricket.team', string='Team')
    performance_ids = fields.One2many('cricket.performance', 'player_id', string='Performances')

    total_runs = fields.Integer(compute='_compute_stats', string='Total Runs', store=True)
    total_matches = fields.Integer(compute='_compute_stats', string='Total Matches', store=True)
    total_balls_faced = fields.Integer(compute='_compute_stats', string='Total Balls Faced', store=True)
    career_strike_rate = fields.Float(compute='_compute_stats', string='Career Strike Rate', store=True)

    total_wickets = fields.Integer(compute='_compute_stats', string='Total Wickets', store=True)
    total_balls_bowled = fields.Integer(compute='_compute_stats', string='Total Balls Bowled', store=True)
    total_overs_bowled = fields.Float(compute='_compute_stats', string='Total Overs Bowled', store=True)
    total_maidens = fields.Integer(compute='_compute_stats', string='Total Maidens', store=True)
    total_runs_conceded = fields.Integer(compute='_compute_stats', string='Total Runs Conceded', store=True)
    career_economy_rate = fields.Float(compute='_compute_stats', string='Career Economy Rate', store=True)

    total_catches = fields.Integer(compute='_compute_stats', string='Total Catches', store=True)
    total_stumpings = fields.Integer(compute='_compute_stats', string='Total Stumpings', store=True)

    @api.depends(
        'performance_ids.runs', 'performance_ids.balls_faced',
        'performance_ids.wickets_taken', 'performance_ids.balls_bowled',
        'performance_ids.maidens', 'performance_ids.runs_conceded',
        'performance_ids.catches_taken', 'performance_ids.stumpings_done',
    )
    def _compute_stats(self):
        for player in self:
            perfs = player.performance_ids

            player.total_runs = sum(perfs.mapped('runs'))
            player.total_matches = len(perfs)
            player.total_balls_faced = sum(perfs.mapped('balls_faced'))
            player.career_strike_rate = (
                player.total_runs / player.total_balls_faced * 100
            ) if player.total_balls_faced else 0.0

            player.total_wickets = sum(perfs.mapped('wickets_taken'))
            player.total_balls_bowled = sum(perfs.mapped('balls_bowled'))
            player.total_overs_bowled = (
                (player.total_balls_bowled // 6) + (player.total_balls_bowled % 6) / 10.0
            )
            player.total_maidens = sum(perfs.mapped('maidens'))
            player.total_runs_conceded = sum(perfs.mapped('runs_conceded'))
            player.career_economy_rate = (
                player.total_runs_conceded / player.total_balls_bowled * 6
            ) if player.total_balls_bowled else 0.0

            player.total_catches = sum(perfs.mapped('catches_taken'))
            player.total_stumpings = sum(perfs.mapped('stumpings_done'))

    @api.constrains('age')
    def _check_age(self):
        for player in self:
            if player.age <= 14:
                raise ValidationError('Players Must Be Older Than 14')