import io
import sys
# prefer new SDK when available
try:
    import google.genai as genai
except Exception:
    try:
        import google.generativeai as genai
    except Exception:
        genai = None
from app import cli_finance_add

buf = io.StringIO()
old = sys.stdout
sys.stdout = buf
rc = cli_finance_add(["almoço 10 reais", "--yes", "--db", "manual_fin.json"])
s = buf.getvalue()
sys.stdout = old
print('RC:', rc)
print('OUT:', repr(s))
try:
    print('FILE:', open('manual_fin.json','r', encoding='utf-8').read())
except Exception as e:
    print('FILE ERR', e)
