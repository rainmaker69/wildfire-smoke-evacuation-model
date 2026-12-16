"""Casualty-risk scenario report (milestone M10).

Builds ``outputs/report.odt`` with odfpy (opened/converted by LibreOffice: ``soffice
--headless --convert-to pdf``). Sections: scenario matrix (alert timing x wind x response
delay x road closures), per-scenario metrics (clearance time, households overrun, people
exposed above PM2.5 thresholds by dose, expected casualty-risk index), map snapshots, and the
four acceptance-criteria results.
"""

from __future__ import annotations


def build_report(*args, **kwargs):
    """TODO(M10): assemble the ODT report from scenario outputs."""
    raise NotImplementedError("report generation is milestone M10")
