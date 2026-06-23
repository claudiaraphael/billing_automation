import pandas as pd
from modules.reconciliacao import reconcile

def test_cliente_em_aberto():
    totais = {"Clínica X": 1000.0}
    pagamentos = pd.DataFrame(columns=["cliente", "valor_pago"])
    result = reconcile(totais, pagamentos)
    assert result["status"].iloc[0] == "⚠️ Em aberto"

def test_cliente_pago():
    totais = {"Clínica X": 1000.0}
    pagamentos = pd.DataFrame([{"cliente": "Clínica X", "valor_pago": 1000.0}])
    result = reconcile(totais, pagamentos)
    assert result["status"].iloc[0] == "✅ Pago"