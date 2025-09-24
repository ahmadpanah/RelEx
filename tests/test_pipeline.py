import pytest
from relex.extractor import extract_cir
from relex.validator import validate_cir
from relex.compliance.checker import check_compliance
from relex.emitter.yaml_emitter import emit_yaml

def test_extract_and_emit():
    chunk = "The checkout service must maintain a p99 latency of below 450 ms over any 5-minute window."
    cir = extract_cir(chunk)
    assert cir is not None
    assert validate_cir(cir)
    assert check_compliance(cir)
    yaml_str = emit_yaml(cir)
    assert 'latency' in yaml_str or 'slo' in yaml_str
