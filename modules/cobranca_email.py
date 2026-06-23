"""
Módulo 3 — Cobrança por Email com IA
Usa Ollama (local, sem custo) para gerar emails de cobrança
personalizados para clientes com saldo em aberto.
"""

from pathlib import Path
import requests
import pandas as pd


OUTPUT_DIR = Path(__file__).parent.parent / "output"
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2"


def build_prompt(cliente: str, saldo: float, dias_atraso: int = 15) -> str:
    """Monta o prompt de cobrança para o Ollama."""
    return f"""Você é um assistente financeiro profissional de um laboratório de análises clínicas.

Escreva um email de cobrança em português brasileiro para o seguinte cliente:

- Cliente: {cliente}
- Valor em aberto: R$ {saldo:,.2f}
- Dias de atraso: {dias_atraso} dias
- Referência: Competência MAI/2026

Instruções:
- Tom profissional mas cordial
- Máximo 5 parágrafos
- Incluir assunto do email na primeira linha no formato "Assunto: ..."
- Não inventar dados bancários ou prazos específicos
- Finalizar pedindo confirmação de recebimento

Escreva apenas o email, sem explicações adicionais.
"""


def generate_email_ollama(prompt: str) -> str:
    """Chama o Ollama localmente e retorna o email gerado."""
    try:
        response = requests.post(
            OLLAMA_URL,
            json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
            timeout=60,
        )
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except requests.exceptions.ConnectionError:
        return "[ERRO] Ollama não está rodando. Execute: ollama serve"
    except Exception as e:
        return f"[ERRO] Falha ao gerar email: {e}"


def parse_subject(email_text: str) -> tuple[str, str]:
    """Extrai assunto e corpo do email gerado pelo Ollama."""
    lines = email_text.strip().splitlines()
    assunto = "Cobrança LabTech Análises"
    corpo_start = 0

    for i, line in enumerate(lines):
        if line.lower().startswith("assunto:"):
            assunto = line.split(":", 1)[1].strip()
            corpo_start = i + 1
            break

    corpo = "\n".join(lines[corpo_start:]).strip()
    return assunto, corpo


def generate_all_emails(debtors_df: pd.DataFrame) -> list[dict]:
    """Gera emails para todos os clientes devedores. Retorna lista de dicts."""
    OUTPUT_DIR.mkdir(exist_ok=True)
    output_file = OUTPUT_DIR / "emails_cobranca.txt"
    results = []
    file_blocks = []

    print(f"\n[Módulo 3] Gerando emails de cobrança via Ollama ({OLLAMA_MODEL})...")

    for _, row in debtors_df.iterrows():
        cliente = row["cliente"]
        saldo = row["saldo_devedor"]
        print(f"  → Gerando email para: {cliente}...")

        email_text = generate_email_ollama(build_prompt(cliente, saldo))
        assunto, corpo = parse_subject(email_text)

        results.append({"cliente": cliente, "assunto": assunto, "corpo": corpo})
        file_blocks.append(f"{'='*60}\nCLIENTE: {cliente}\n{'='*60}\n{email_text}\n\n")
        print(f"  ✓ Email gerado para {cliente}")

    with open(output_file, "w", encoding="utf-8") as f:
        f.writelines(file_blocks)

    print(f"  → Emails salvos em: {output_file.name}")
    return results


def main(debtors_df: pd.DataFrame) -> list[dict]:
    """Executa geração de emails para devedores."""
    if debtors_df.empty:
        print("\n[Módulo 3] Nenhum devedor encontrado. Nenhum email gerado.")
        return []
    return generate_all_emails(debtors_df)


if __name__ == "__main__":
    test_df = pd.DataFrame([
        {"cliente": "Clínica Bem Estar", "saldo_devedor": 1060.00},
        {"cliente": "Centro Médico Alpha", "saldo_devedor": 1540.00},
    ])
    main(test_df)