from odoo import api, models


class AropReportDocument(models.AbstractModel):
    """ Values of the PDF export template: prepared by services/export.py. """
    _name = 'report.all_reports_one_place.report_document'
    _description = 'Reporting: PDF export'

    @api.model
    def _get_report_values(self, docids, data=None):
        values = dict((data or {}).get('arop') or {})
        company = self.env['res.company'].browse(values.get('company_id')) if values.get('company_id') else self.env.company
        return {'arop': values, 'company': company, 'doc_ids': [], 'docs': self.env['arop.report.definition']}
