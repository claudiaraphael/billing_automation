# LabTech Financeiro — CLAUDE.md

## Contexto
MVP de automação financeira para portfólio. Empresa fictícia "LabTech Análises".
Projeto enxuto: mínimo de arquivos, máximo de clareza.

## Stack
- Python 3.11+
- pandas — leitura e cruzamento de CSV
- openpyxl — geração de Excel formatado
- requests — chamadas REST (Focus NF API simulada)
- ollama — geração de emails de cobrança (local, sem custo)
- streamlit — dashboard de contas a receber (módulo 4, por último)

## Estrutura de arquivos
```
labtech-financeiro/
├── CLAUDE.md
├── README.md
├── requirements.txt
├── run.py                  # entrypoint único: roda tudo em sequência
├── data/
│   ├── exames.csv          # input: produção do mês
│   ├── contratos.csv       # input: tabela de preços por cliente
│   └── pagamentos.csv      # input: pagamentos recebidos
├── output/                 # gerado automaticamente
│   ├── cobranca_CLIENTE.xlsx
│   └── emails_cobranca.txt
└── modules/
    ├── billing.py          # módulo 1: CSV → Excel
    ├── reconciliacao.py    # módulo 2: cruzar pagamentos x cobranças
    └── cobranca_email.py   # módulo 3: Ollama → email personalizado
```

## Convenções obrigatórias
- Nomes de variáveis e funções em inglês
- Comentários e docstrings em português
- Type hints em todas as funções
- Cada módulo tem função main() testável isoladamente
- Nunca hardcodar caminhos — usar pathlib.Path
- Dados fictícios mas realistas (CNPJ, valores, datas brasileiras)

## Ordem de implementação
1. Criar CSVs de dados fictícios em data/
2. modules/billing.py
3. modules/reconciliacao.py
4. modules/cobranca_email.py
5. run.py integrando tudo
6. README.md explicando como rodar

## Não fazer
- Sem banco de dados (CSV é suficiente para MVP)
- Sem autenticação
- Sem testes unitários (portfólio, não produção)
- Sem Docker
- Não criar arquivos fora da estrutura acima
- Não instalar libs além das listadas

## Ollama
- Modelo: llama3.2 (leve, roda em CPU)
- Endpoint local: http://localhost:11434
- Usar apenas no módulo cobranca_email.py
- Prompt sempre em português, resposta em português
