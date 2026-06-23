"""
Módulo 1 — Billing
Lê CSV de exames realizados, cruza com tabela de contratos
e gera Excel de cobrança formatado por cliente.
"""

from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


DATA_DIR = Path(__file__).parent.parent / "data"
OUTPUT_DIR = Path(__file__).parent.parent / "output"


def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Carrega os CSVs de exames e contratos."""
    exames = pd.read_csv(DATA_DIR / "exames.csv")
    contratos = pd.read_csv(DATA_DIR / "contratos.csv")
    return exames, contratos


def calculate_billing(exames: pd.DataFrame, contratos: pd.DataFrame) -> pd.DataFrame:
    """Cruza exames realizados com preços do contrato e calcula total por linha."""
    merged = exames.merge(contratos, on=["cliente", "exame"], how="left")
    merged["total"] = merged["quantidade"] * merged["preco_unitario"]
    return merged


def generate_excel(billing_df: pd.DataFrame) -> dict[str, float]:
    """
    Gera um arquivo Excel por cliente com formatação profissional.
    Retorna dicionário {cliente: valor_total}.
    """
    OUTPUT_DIR.mkdir(exist_ok=True)
    totais: dict[str, float] = {}

    for cliente, group in billing_df.groupby("cliente"):
        wb = Workbook()
        ws = wb.active
        ws.title = "Cobrança"

        # --- Cabeçalho da empresa ---
        ws.merge_cells("A1:E1")
        ws["A1"] = "LabTech Análises — Relatório de Cobrança"
        ws["A1"].font = Font(bold=True, size=14)
        ws["A1"].alignment = Alignment(horizontal="center")

        ws.merge_cells("A2:E2")
        ws["A2"] = f"Cliente: {cliente}"
        ws["A2"].font = Font(bold=True, size=11)

        ws.merge_cells("A3:E3")
        ws["A3"] = f"Referência: MAI/2026"
        ws["A3"].font = Font(italic=True)

        # --- Cabeçalho da tabela ---
        headers = ["Exame", "Quantidade", "Preço Unitário (R$)", "Total (R$)", "Data"]
        header_fill = PatternFill("solid", fgColor="1F4E79")
        header_font = Font(bold=True, color="FFFFFF")

        for col, header in enumerate(headers, start=1):
            cell = ws.cell(row=5, column=col, value=header)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center")

        # --- Dados ---
        row_fill_alt = PatternFill("solid", fgColor="D6E4F0")
        for i, (_, row) in enumerate(group.iterrows(), start=6):
            fill = row_fill_alt if i % 2 == 0 else PatternFill()
            values = [row["exame"], row["quantidade"],
                      row["preco_unitario"], row["total"], row["data"]]
            for col, val in enumerate(values, start=1):
                cell = ws.cell(row=i, column=col, value=val)
                cell.fill = fill
                if col in (3, 4):
                    cell.number_format = 'R$ #,##0.00'

        # --- Total geral ---
        total_row = 6 + len(group)
        total = group["total"].sum()
        totais[str(cliente)] = float(total)

        ws.cell(row=total_row, column=3, value="TOTAL").font = Font(bold=True)
        total_cell = ws.cell(row=total_row, column=4, value=total)
        total_cell.font = Font(bold=True, color="C00000")
        total_cell.number_format = 'R$ #,##0.00'

        # --- Ajusta largura das colunas ---
        for col in range(1, 6):
            ws.column_dimensions[get_column_letter(col)].width = 22

        filename = OUTPUT_DIR / f"cobranca_{str(cliente).replace(' ', '_')}.xlsx"
        wb.save(filename)
        print(f"  ✓ Excel gerado: {filename.name}")

    return totais


def main() -> dict[str, float]:
    """Executa o módulo de billing completo."""
    print("\n[Módulo 1] Gerando cobranças em Excel...")
    exames, contratos = load_data()
    billing_df = calculate_billing(exames, contratos)
    totais = generate_excel(billing_df)
    print(f"  → Total geral: R$ {sum(totais.values()):,.2f}")
    return totais


if __name__ == "__main__":
    main()
