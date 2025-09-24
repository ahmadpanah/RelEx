"""
Compliance checker using SWI-Prolog (swiplserver)
"""
import os
import yaml
from swiplserver import PrologMQI, PrologThread

def load_service_graph(path="configs/services.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)["services"]

def build_prolog_facts(services):
    facts = []
    for svc in services:
        facts.append(f'service("{svc["name"]}").')
        for dep in svc.get("depends_on", []):
            facts.append(f'depends_on("{svc["name"]}", "{dep}").')
        if "sla" in svc:
            for k, v in svc["sla"].items():
                facts.append(f'sla("{svc["name"]}", "{k}", {v}).')
    return "\n".join(facts)

def check_compliance(cir: dict, service_graph_path="configs/services.yaml") -> bool:
    # Only check for availability SLOs for demo
    if "availability" not in cir["name"]:
        return True
    services = load_service_graph(service_graph_path)
    prolog_code = build_prolog_facts(services)
    # Add compliance rule: SLO cannot exceed min upstream SLA
    rule = """
    compliant(Service, Slo) :-
        sla(Service, "availability", Sla),
        Slo =< Sla,
        (forall(depends_on(Service, Dep), (sla(Dep, "availability", DepSla), Slo =< DepSla))).
    """
    service_name = cir["name"].replace("-availability", "")
    slo = cir["threshold"]["value"]
    with PrologMQI() as mqi:
        with mqi.create_thread() as prolog:
            prolog.query("assertz((%s))" % prolog_code.replace("\n", "). assertz("))
            prolog.query("assertz((%s))" % rule.replace("\n", " "))
            q = f'compliant("{service_name}", {slo})'
            result = list(prolog.query(q))
            return bool(result)
