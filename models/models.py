# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class autoescuela(models.Model):
#     _name = 'autoescuela.autoescuela'
#     _description = 'autoescuela.autoescuela'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

from odoo import models, fields, api # type: ignore

class autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _descripcion = 'Tabla que contiene todo la información de autoescuela'
    
    
    name =  fields.Char(string='Nombre', required=True)
    domicilio = fields.Char(string='Domilcilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Contacto')
    
class profesor(models.Model):
    _name = 'autoescuela.profesor'
    _descripcion = 'Tabla que contiene todo la información de profesor'
    
    
    name =  fields.Char(string='Nombre', required=True)
    dni =  fields.Char(string='DNI', required=True)
    coche =  fields.Char(string='Coche',)
    matricula =  fields.Char(string='Matricula')
    date =  fields.Date(string='Fecha')
    antiguedad =  fields.Integer(string='Antigüedad', compute='_getAntiguedad')

class alumno(models.Model):
    _name = 'autoescuela.alumno'
    _descripcion = 'Tabla que contiene todo la información de alumnos inscritos en la autoescuela'
    
    name =  fields.Char(string='Nombre', required=True)
    dni =  fields.Char(string='DNI', required=True)
    domicilio =  fields.Char(string='Domicilio')
    matricula =  fields.Char(string='Matricula')

class examen(models.Model):
    _name = 'autoescuela.examen'
    _descripcion = 'Tabla que contiene todo la información de los examenes'
    
    
    name =  fields.Char(string='Nombre')
    date =  fields.Date(string='Fecha')
    moneda_id=fields.Many2one('res.currency', string="Moneda")
    precio =  fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases =  fields.Integer(string='Clases')
    carnet =  fields.Char(string='Carnet', required=True, help='AM = Ciclomotores (hasta 50 cc),\ A1 = Motocicletas (potencia máxima 11kW), \ A1 = Motocicletas (potencia máxima 35kW), \ A = Motocicletas y triciclos de motor, \ B = Automóciles (MMA hasta 3.500 kg)')
    aprobado =  fields.Boolean(string='Aprobado')
