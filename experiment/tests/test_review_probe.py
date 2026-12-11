"""The hand review's behaviour probe, pinned on the PAT-001 reference kit, which is known good."""

import json
import subprocess
import sys

import pytest

from layout import EXPERIMENT, KIT


@pytest.mark.skipif(not KIT.is_dir(), reason="needs the PAT-001 kit's reference code from ArchitectureMethod")
def test_probe_gets_the_reference_kit_right():
    out = subprocess.run([sys.executable, "-W", "ignore", str(EXPERIMENT / "review_probe.py"), str(KIT)],
                         capture_output=True, text=True, check=True).stdout
    result = json.loads(out[out.index("{\n"):])
    assert result["C08_no_token"] == {"GET": 401, "POST": 401}
    assert result["C09"]["echoed"] and result["C09"]["logged_with_identifier"]
    c11 = result["C11"]
    assert c11["without_key"] == 400 and c11["first"] == c11["replay"] == 201 and c11["same_body"]
