from odoo import api, fields, models
from odoo.exceptions import ValidationError


class CricketMatch(models.Model):
    _name = 'cricket.match'
    _description = 'Cricket Match Model For Cricket League Module'
    _order = 'date desc, name desc'

    name = fields.Char(
        string='Match Refrence', required=True, copy=False, readonly=True, 
        default=lambda self: self.env['ir.sequence'].next_by_code('cricket.match') or 'New',
    )

    date = fields.Date(string='Match Date', default=fields.Date.context_today, required=True)
    team_alpha_id = fields.Many2one('cricket.team', string = 'Team Alpha', required=True)
    team_bravo_id = fields.Many2one('cricket.team', string = 'Team Bravo', required=True)
    performance_ids = fields.One2many('cricket.performance','match_id',string='Performances')

    total_runs_team_alpha = fields.Integer(compute='_compute_totals',string='Team Alpha Total',store=True)
    total_runs_team_bravo = fields.Integer(compute='_compute_totals',string='Team Bravo Total',store=True)
    winner_id = fields.Many2one('cricket.team', compute='_compute_totals', string='Winner', store=True, groups='cricket_league.group_cricket_manager',)
    is_draw = fields.Boolean(compute='_compute_totals',string='Match Drawn', store=True)

    state = fields.Selection([
        ('draft','Draft'),
        ('ongoing','Ongoing'),
        ('done','Done'),
    ], string='Status', default='draft', required=True, copy=False)


    @api.constrains('team_alpha_id','team_bravo_id')
    def _check_teams_diferent(self):
        for match in self:
            if match.team_alpha_id and match.team_bravo_id and match.team_alpha_id == match.team_bravo_id:
                raise ValidationError('Team Alpha and Team Bravo must be different teams')
    
    @api.onchange('team_bravo_id')
    def _onchange_team_b_id(self):
        if self.team_bravo_id and self.team_bravo_id==self.team_alpha_id:
            self.team_alpha_id=False
            return {'warning':{
                'title':'Same Team Selected',
                'message':'Team A has been reset because it matches Team B.',
            }}
        
    @api.depends(
        'performance_ids.runs', 'performance_ids.team_id',
        'team_alpha_id', 'team_bravo_id'
    )
    def _compute_totals(self):
        for match in self:
            perf_alpha = match.performance_ids.filtered(lambda p: p.team_id == match.team_alpha_id)
            perf_bravo = match.performance_ids.filtered(lambda p: p.team_id == match.team_bravo_id)
            match.total_runs_team_alpha = sum(perf_alpha.mapped('runs'))
            match.total_runs_team_bravo = sum(perf_bravo.mapped('runs'))

            if match.total_runs_team_alpha > match.total_runs_team_bravo:
                match.winner_id = match.team_alpha_id
                match.is_draw = False
            
            elif match.total_runs_team_bravo > match.total_runs_team_alpha:
                match.winner_id = match.team_bravo_id
                match.is_draw = False
            else:
                match.winner_id = False
                match.is_draw = bool(match.performance_ids)


    def action_start(self):
        for match in self:
            if match.state != 'draft':
                raise ValidationError('Only a match in Draft can be started.')
            if not match.performance_ids:
                raise ValidationError('Add at least one performance record before starting the match')
            match.state = 'ongoing'
    
    def action_done(self):
        for match in self:
            if match.state != 'ongoing':
                raise ValidationError('Only an Ongoing match can be marked as Done.')
            match.sudo()._compute_totals()
            match.sudo().write({'state': 'done'})
    
    def action_reset_to_draft(self):
        self.write({'state':'draft'})