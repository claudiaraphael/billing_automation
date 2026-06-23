"""
Módulo 4 — Envio de Emails via SMTP
Envia os emails gerados pelo Ollama usando Gmail + App Password.
"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(destinatario: str, assunto: str, corpo: str) -> bool:
    """Envia um email via Gmail SMTP. Retorna True se enviado com sucesso."""
    msg = MIMEMultipart()
    msg["From"] = EMAIL_USER
    msg["To"] = destinatario
    msg["Subject"] = assunto
    msg.attach(MIMEText(corpo, "plain", "utf-8"))

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_USER, EMAIL_PASSWORD)
            server.sendmail(EMAIL_USER, destinatario, msg.as_string())
        return True
    except Exception as e:
        print(f"  [ERRO] Falha ao enviar para {destinatario}: {e}")
        return False


def main(emails: list[dict]) -> None:
    """
    Envia todos os emails gerados pelo módulo de cobrança.
    Para demo, todos os emails são enviados para o próprio remetente.
    """
    if not emails:
        print("\n[Módulo 4] Nenhum email para enviar.")
        return

    print(f"\n[Módulo 4] Enviando {len(emails)} email(s) via Gmail...")

    for item in emails:
        destinatario = EMAIL_USER  # demo: envia para si mesmo
        print(f"  → Enviando para {destinatario} | Cliente: {item['cliente']}...")
        ok = send_email(destinatario, item["assunto"], item["corpo"])
        if ok:
            print(f"  ✓ Enviado: {item['assunto']}")


if __name__ == "__main__":
    # Teste isolado
    test_emails = [{"cliente": "Clínica Teste", "assunto": "Cobrança Teste", "corpo": "Corpo do email de teste."}]
    main(test_emails)
