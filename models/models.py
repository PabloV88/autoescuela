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
    name =  fields.Char(string='Nombre', required=True)
    dni =  fields.Char(string='DNI', required=True)
    coche =  fields.Char(string='Coche',)
    matricula =  fields.Char(string='Matricula')
    date =  fields.Date(string='Fecha')
    antiguedad =  fields.Integer(string='Antigüedad', compute='_getAntiguedad')

class alumno(models.Model):
    name =  fields.Char(string='Nombre', required=True)
    dni =  fields.Char(string='DNI', required=True)
    domicilio =  fields.Char(string='Domicilio')
    matricula =  fields.Char(string='Matricula')

class examen(models.Model):
    name =  fields.Char(string='Nombre')
    date =  fields.Date(string='Fecha')
    precio =  fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases =  fields.Integer(string='Clases')
    carnet =  fields.Char(string='Carnet', required=True, help='AM = Ciclomotores (hasta 50 cc),\ A1 = Motocicletas (potencia máxima 11kW), \ A1 = Motocicletas (potencia máxima 35kW), \ A = Motocicletas y triciclos de motor, \ B = Automóciles (MMA hasta 3.500 kg)')
    aprobado =  fields.Boolean(string='Aprobado')
