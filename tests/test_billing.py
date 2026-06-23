import pandas as pd
from modules.billing import calculate_billing

def test_calculate_billing():
    exames = pd.DataFrame([
        {"cliente": "Hospital X", "exame": "Hemograma", "quantidade": 10, "data": "2026-05-01"}
    ])
    contratos = pd.DataFrame([
        {"cliente": "Hospital X", "exame": "Hemograma", "preco_unitario": 35.0}
    ])
    result = calculate_billing(exames, contratos)
    assert result["total"].iloc[0] == 350.0