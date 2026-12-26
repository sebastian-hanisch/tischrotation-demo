"""Die Lesehilfe steht nur einmal: im erzeugten Block der App (tools/set_demo_explainer.py im Website-Repo). Der Formelblock darunter wiederholt weder die Lesehilfe noch die Symboltabelle."""

import os
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent


def test_lesehilfe_und_symboltabelle_stehen_genau_einmal():
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=int(os.environ.get("APPTEST_TIMEOUT", "300")))
    at.run()
    assert not at.exception, [str(e) for e in at.exception]
    body = "\n".join(m.value for m in at.markdown)
    assert body.count("**Lesehilfe.**") == 1
    assert body.count("| Symbol | Bedeutung |") == 1
