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

from datetime import date
from dateutil.relativedelta import relativedelta
from odoo import models, fields, api # type: ignore

class autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Tabla que contiene todo la información de autoescuela'
    
    
    name =  fields.Char(string='Nombre', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    examen_ids = fields.Many2many('autoescuela.examen', string='examen')
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id', string='Profesor')
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string='Alumnos')
    contacto = fields.Char(string='Contacto')
    
class profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Tabla que contiene todo la información de profesor'
    
    
    name =  fields.Char(string='Nombre', required=True)
    dni =  fields.Char(string='DNI', required=True)
    coche =  fields.Char(string='Coche',)
    matricula =  fields.Char(string='Matricula')
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string= 'autoescuela')
    incorporacion =  fields.Date(string='Incorporacion')
    antiguedad =  fields.Integer(string='Antigüedad', compute='_get_antiguedad')
    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string='Alumnos')
    
    @api.depends('incorporacion')
    def _get_antiguedad(self):
        hoy = date.today()
        for prof in self:
            if prof.incorporacion:
                prof.antiguedad = relativedelta(hoy, prof.incorporacion).years
            else:
                prof.antiguedad = 0

class alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Tabla que contiene todo la información de alumnos inscritos en la autoescuela'
    
    name =  fields.Char(string='Nombre', required=True)
    dni =  fields.Char(string='DNI', required=True)
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string= 'autoescuela')
    profesor_id = fields.Many2one('autoescuela.profesor', string = 'ID profesor')
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string='Exámenes')
    domicilio =  fields.Char(string='Domicilio')
    matricula =  fields.Char(string='Matricula')

class examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Tabla que contiene todo la información de los examenes'
    
    
    name =  fields.Char(string='Nombre')
    fecha = fields.Date(string='Fecha')
    autoescuela_ids = fields.Many2many('autoescuela.autoescuela', string='Autoescuelas')
    alumno_id = fields.Many2one('autoescuela.alumno', string='Alumno', required=True)
    moneda_id = fields.Many2one('res.currency', string="Moneda")
    precio =  fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases =  fields.Integer(string='Clases')
    carnet =  fields.Char(string='Carnet', required=True, help='AM = Ciclomotores (hasta 50 cc),\ A1 = Motocicletas (potencia máxima 11kW), \ A2 = Motocicletas (potencia máxima 35kW), \ A = Motocicletas y triciclos de motor, \ B = Automóviles (MMA hasta 3.500 kg)')
    aprobado =  fields.Boolean(string='Aprobado')