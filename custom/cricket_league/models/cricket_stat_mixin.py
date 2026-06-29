from odoo import api, fields, models

class CricketStatMixin(models.AbstractModel):
    _name = 'cricket.stat.mixin'
    _description = 'Cricket State Mixin Abstract Model'

    runs = fields.Integer(string='Runs',default=0)
    balls_faced = fields.Integer(string='Balls Faced',default=0)
    strike_rate = fields.Float(string='Strike Rate', compute='_compute_strike_rate', store=True,)

    @api.depends('runs','balls_faced')
    def _compute_strike_rate(self):
        for rec in self:
            if rec.balls_faced:
                rec.strike_rate = (rec.runs/rec.balls_faced) * 100
            else:
                rec.strike_rate = 0.0