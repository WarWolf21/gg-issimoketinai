# Usage: python build.py  -> writes index.html with the GG logo embedded
import base64, pathlib
here = pathlib.Path(__file__).parent
logo = base64.b64encode((here / "GG_Prekyba_logo_baltas.svg").read_bytes()).decode()
tpl = (here / "template.html").read_text(encoding="utf-8")
(here / "index.html").write_text(tpl.replace("{{LOGO}}", logo), encoding="utf-8")
print("index.html written")
