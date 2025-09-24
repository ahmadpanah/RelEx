"""
YAML emitter for CIR using Jinja2 templates
"""
import yaml
from jinja2 import Template

_SLO_TEMPLATE = """
slo:
    name: {{ cir.name }}
    metric:
        expr: {{ cir.metric.expr | tojson }}
        unit: {{ cir.metric.unit | tojson }}
        labels: {{ cir.metric.labels | tojson }}
    threshold:
        op: {{ cir.threshold.op | tojson }}
        value: {{ cir.threshold.value }}
        percentile: {{ cir.threshold.percentile | tojson }}
    window:
        duration: {{ cir.window.duration }}
        rollup: {{ cir.window.rollup | tojson }}
    budget:
        error_budget: {{ cir.budget.error_budget }}
        alert_burn_rate: {{ cir.budget.alert_burn_rate }}
    meta: {{ cir.meta | tojson }}
"""

def emit_yaml(cir: dict) -> str:
        # Use Jinja2 template for vendor-specific YAML emission
        template = Template(_SLO_TEMPLATE)
        yaml_str = template.render(cir=cir)
        # Optionally, re-parse and pretty-print with PyYAML for formatting
        return yaml.safe_dump(yaml.safe_load(yaml_str), sort_keys=False, allow_unicode=True)
