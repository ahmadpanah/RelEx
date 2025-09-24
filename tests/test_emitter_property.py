# Example property-based test for emitter
from hypothesis import given, strategies as st
from relex.emitter.yaml_emitter import emit_yaml

def cir_strategy():
    return st.fixed_dictionaries({
        'name': st.text(min_size=1, max_size=32),
        'metric': st.fixed_dictionaries({
            'expr': st.text(min_size=1, max_size=32),
            'unit': st.sampled_from(['seconds', 'ms', 'count']),
            'labels': st.dictionaries(st.text(min_size=1, max_size=8), st.text(min_size=1, max_size=8))
        }),
        'threshold': st.fixed_dictionaries({
            'op': st.sampled_from(['<=', '>=', '=']),
            'value': st.floats(min_value=0, max_value=1000),
            'percentile': st.one_of(st.none(), st.floats(min_value=0, max_value=100))
        }),
        'window': st.fixed_dictionaries({
            'duration': st.integers(min_value=1, max_value=86400),
            'rollup': st.sampled_from(['avg', 'sum'])
        }),
        'budget': st.fixed_dictionaries({
            'error_budget': st.floats(min_value=0, max_value=1),
            'alert_burn_rate': st.floats(min_value=0, max_value=10)
        }),
        'meta': st.dictionaries(st.text(min_size=1, max_size=8), st.text(min_size=1, max_size=16))
    })

@given(cir=cir_strategy())
def test_emit_yaml_property(cir):
    yaml_str = emit_yaml(cir)
    assert 'slo:' in yaml_str
    assert cir['name'] in yaml_str
