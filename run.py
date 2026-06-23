"""
LabTech Financeiro — Entrypoint principal
Executa o pipeline completo de automação financeira com um único comando:

    python run.py
"""

from modules.billing import main as run_billing
from modules.reconciliacao import main as run_reconciliacao, get_debtors
from modules.cobranca_email import main as run_cobranca
from modules.envio_email import main as run_envio


def main() -> None:
    print("=" * 50)
    print("  LabTech Financeiro — Automação Financeira")
    print("=" * 50)

    # Módulo 1: CSV → Excel de cobrança por cliente
    totais = run_billing()

    # Módulo 2: Reconcilia pagamentos, identifica devedores
    reconciliacao_df = run_reconciliacao(totais)
    devedores_df = get_debtors(reconciliacao_df)

    # Módulo 3: Ollama gera emails personalizados
    emails = run_cobranca(devedores_df)

    # Módulo 4: Envia emails via Gmail SMTP
    run_envio(emails)

    print("\n" + "=" * 50)
    print("  Pipeline finalizado. Verifique a pasta /output")
    print("=" * 50)


if __name__ == "__main__":
    main()
