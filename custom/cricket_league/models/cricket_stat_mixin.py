from odoo import api, fields, models


class CricketStatMixin(models.AbstractModel):
    _name = 'cricket.stat.mixin'
    _description = 'Cricket Stat Mixin Abstract Model'

    
    runs = fields.Integer(string='Runs', default=0)
    balls_faced = fields.Integer(string='Balls Faced', default=0)
    strike_rate = fields.Float(string='Strike Rate', compute='_compute_strike_rate', store=True)

    
    balls_bowled = fields.Integer(string='Balls Bowled', default=0)
    overs_bowled = fields.Float(string='Overs Bowled', compute='_compute_overs_bowled', store=True)
    maidens = fields.Integer(string='Maidens', default=0)
    wickets_taken = fields.Integer(string='Wickets Taken', default=0)
    runs_conceded = fields.Integer(string='Runs Conceded', default=0)
    economy_rate = fields.Float(string='Economy Rate', compute='_compute_economy_rate', store=True)

    
    catches_taken = fields.Integer(string='Catches Taken', default=0)
    stumpings_done = fields.Integer(string='Stumpings Done', default=0)

    @api.depends('runs', 'balls_faced')
    def _compute_strike_rate(self):
        for rec in self:
            rec.strike_rate = (rec.runs / rec.balls_faced * 100) if rec.balls_faced else 0.0

    @api.depends('balls_bowled')
    def _compute_overs_bowled(self):
        for rec in self:
            rec.overs_bowled = (rec.balls_bowled // 6) + (rec.balls_bowled % 6) / 10.0

    @api.depends('runs_conceded', 'balls_bowled')
    def _compute_economy_rate(self):
        for rec in self:
            rec.economy_rate = (rec.runs_conceded / rec.balls_bowled * 6) if rec.balls_bowled else 0.0