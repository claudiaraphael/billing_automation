"""
Módulo 2 — Reconciliação
Cruza os valores cobrados com os pagamentos recebidos
e identifica clientes em atraso.
"""

from pathlib import Path
import pandas as pd


DATA_DIR = Path(__file__).parent.parent / "data"


def load_payments() -> pd.DataFrame:
    """Carrega CSV de pagamentos recebidos."""
    return pd.read_csv(DATA_DIR / "pagamentos.csv")


def reconcile(totais: dict[str, float], pagamentos_df: pd.DataFrame) -> pd.DataFrame:
    """
    Compara o que foi cobrado com o que foi pago.
    Retorna DataFrame com status de cada cliente.
    """
    rows = []
    for cliente, valor_cobrado in totais.items():
        pagamento = pagamentos_df[pagamentos_df["cliente"] == cliente]
        valor_pago = float(pagamento["valor_pago"].sum()) if not pagamento.empty else 0.0
        saldo = valor_cobrado - valor_pago

        status = "✅ Pago" if saldo <= 0 else "⚠️ Em aberto"
        rows.append({
            "cliente": cliente,
            "valor_cobrado": valor_cobrado,
            "valor_pago": valor_pago,
            "saldo_devedor": max(saldo, 0),
            "status": status,
        })

    return pd.DataFrame(rows)


def get_debtors(reconciliation_df: pd.DataFrame) -> pd.DataFrame:
    """Retorna apenas os clientes com saldo devedor."""
    return reconciliation_df[reconciliation_df["saldo_devedor"] > 0].copy()


def main(totais: dict[str, float]) -> pd.DataFrame:
    """Executa reconciliação e imprime relatório."""
    print("\n[Módulo 2] Reconciliando pagamentos...")
    pagamentos = load_payments()
    df = reconcile(totais, pagamentos)

    for _, row in df.iterrows():
        print(f"  {row['status']} {row['cliente']} "
              f"— Cobrado: R$ {row['valor_cobrado']:,.2f} "
              f"| Pago: R$ {row['valor_pago']:,.2f} "
              f"| Saldo: R$ {row['saldo_devedor']:,.2f}")
    return df


if __name__ == "__main__":
    # Teste isolado com dados fictícios
    totais_teste = {
        "Hospital São Lucas": 2350.00,
        "Clínica Bem Estar": 1060.00,
        "Centro Médico Alpha": 1540.00,
    }
    main(totais_teste)
