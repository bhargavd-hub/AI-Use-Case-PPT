from odoo import api, fields, models
from odoo.exceptions import ValidationError


class UsecaseCategory(models.Model):
    _name = "usecase.category"
    _description = "Use Case Category"

    name = fields.Char(required=True, index=True)
    description = fields.Text()


class UsecaseEntry(models.Model):
    _name = "usecase.entry"
    _description = "Use Case Entry"
    _rec_name = "title"
    _order = "category_id, title"

    title = fields.Char(required=True, index=True)
    description = fields.Text()
    link = fields.Char()
    category_id = fields.Many2one(
        "usecase.category", required=True, ondelete="restrict", index=True
    )

    _sql_constraints = [
        (
            "title_not_blank",
            "CHECK (char_length(trim(title)) > 0)",
            "Title cannot be empty or blank.",
        ),
    ]

    @api.constrains("link")
    def _check_link_format(self):
        for rec in self:
            if rec.link and not (
                rec.link.startswith("http://") or rec.link.startswith("https://")
            ):
                raise ValidationError(
                    "Link must be a valid URL starting with http:// or https://"
                )
