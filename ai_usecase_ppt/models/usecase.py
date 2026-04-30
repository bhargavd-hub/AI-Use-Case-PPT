from odoo import fields, models


class AiUsecase(models.Model):
    _name = "ai.usecase"
    _description = "AI Use Case"

    name = fields.Char(required=True)
    description = fields.Text()
    problem_statement = fields.Text()
    solution_summary = fields.Text()
    business_value = fields.Text()
    active = fields.Boolean(default=True)
