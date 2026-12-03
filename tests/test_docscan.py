import pytest
import ai.docscan as mod

CASES = [
    ("dso_page_unify", (1,)),
    ("dso_page_order", (1,)),
    ("dso_crop_snapshot", (1,)),
    ("dso_enhance_guard", (1,)),
    ("dso_temp_cleanup", (1,)),
    ("dso_export_size", (1,)),
    ("load_docscan", (1,)),
    ("build_docscan", (1,)),
    ("render_docscan", (1,)),
    ("validate_docscan", (1,)),
    ("metrics_docscan", (1,)),
    ("audit_docscan", (1,)),
    ("fallback_docscan", (1,)),
    ("determinism_docscan", (1,)),
    ("replay_docscan", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
