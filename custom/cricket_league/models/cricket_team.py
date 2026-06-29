from odoo import api, fields, models
from odoo.exceptions import ValidationError

class CricketTeam(models.Model):
    _name = 'cricket.team'
    _description = 'Cricket Team Management Model for Cricket League'
    _order = 'total_points desc, name'

    name = fields.Char(string='Team Name',required=True)
    captain_id = fields.Many2one(
        'cricket.player', string='Captain', domain="[('id','in',player_ids)]",
    )

    player_ids = fields.One2many('cricket.player','team_id',string='Players')

    matches_as_team_alpha = fields.One2many('cricket.match','team_alpha_id',string='Matches as Team Alpha')
    matches_as_team_bravo = fields.One2many('cricket.match','team_bravo_id',string='Matches as Team Bravo')

    match_ids = fields.Many2many('cricket.match', compute='_compute_match_ids',string='Matches')
    player_count = fields.Integer(compute='_compute_player_count', string='Player Count')
    match_count = fields.Integer(compute='_compute_match_count')
    matches_played = fields.Integer(compute='_compute_match_stats',string='Matches Played', store=True)
    matches_won = fields.Integer(compute='_compute_match_stats',string='Matches Won',stored=True)
    total_points = fields.Integer(compute='_compute_match_stats',strong='Total Points',store=True)

    _sql_constraints = [
        ('unique_team_name','unique(name)','A team with this name already exists'),
    ]

    @api.depends('player_ids')
    def _compute_player_count(self):
        for team in self:
            team.player_count = len(team.player_ids)
    
    @api.depends('matches_as_team_alpha','matches_as_team_bravo')
    def _compute_match_count(self):
        for team in self:
            team.match_count = len(team.matches_as_team_alpha | team.matches_as_team_bravo)
    
    @api.depends('matches_as_team_alpha','matches_as_team_bravo')
    def _compute_match_ids(self):
        for team in self:
            team.match_ids = team.matches_as_team_alpha | team.matches_as_team_bravo
    
    @api.depends(
        'matches_as_team_alpha.state','matches_as_team_alpha.winner_id',
        'matches_as_team_bravo.state','matches_as_team_bravo.winner_id',
    )
    def _compute_match_stats(self):
        for team in self:
            all_matches = team.matches_as_team_alpha | team.matches_as_team_bravo
            played = all_matches.filtered(lambda m: m.state == 'done')
            team.matches_played = len(played)
            team.matches_won = len(played.filtered(lambda m: m.winner_id == team))
            team.total_points = team.matches_won * 2
    
    @api.constrains('captain_id','player_ids')
    def _check_captain_in_team(self):
        for team in self:
            if team.captain_id and team.captain_id not in team.player_ids:
                raise ValidationError(
                    "The Captain of a team must be one of its own players."
                )
    
    def action_view_players(self):
        self.ensure_one()
        return {
            'name': 'Players',
            'type': 'ir.actions.act_window',
            'res_model': 'cricket.player',
            'view_mode': 'tree,form',
            'domain': [('team_id','=',self.id)],
            'context': {'default_team_id':self.id},
        }
    
    def action_view_matches(self):
        self.ensure_one()
        return {
            'name':'Matches',
            'type': 'ir.actions.act_window',
            'res_model':'cricket.match',
            'view_mode': 'tree,form',
            'domain':['|',('team_alpha_id','=',self.id),('team_bravo_id','=',self.id)]
        }