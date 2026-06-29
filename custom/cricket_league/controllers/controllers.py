# -*- coding: utf-8 -*-
# from odoo import http


# class CricketLeague(http.Controller):
#     @http.route('/cricket_league/cricket_league', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cricket_league/cricket_league/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('cricket_league.listing', {
#             'root': '/cricket_league/cricket_league',
#             'objects': http.request.env['cricket_league.cricket_league'].search([]),
#         })

#     @http.route('/cricket_league/cricket_league/objects/<model("cricket_league.cricket_league"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cricket_league.object', {
#             'object': obj
#         })

