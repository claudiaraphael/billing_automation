# LabTech Financeiro

Automação financeira para laboratório de análises clínicas.  
Pipeline completo: produção → cobrança → reconciliação → emails de cobrança com IA local.

## O que faz

```
data/exames.csv + data/contratos.csv
        ↓
  Excel por cliente (openpyxl)
        ↓
  Reconciliação com pagamentos
        ↓
  Emails de cobrança via Ollama (IA local, custo zero)
        ↓
  output/cobranca_CLIENTE.xlsx
  output/emails_cobranca.txt
```

## Tecnologias

- `pandas` — leitura e cruzamento de dados financeiros
- `openpyxl` — geração de Excel formatado com estilos e totais
- `requests` — integração com Ollama via HTTP
- `ollama` — LLM local para geração de emails personalizados

## Como rodar

### 1. Instale as dependências
```bash
pip install -r requirements.txt
```

### 2. Instale e inicie o Ollama
```bash
# Instale em: https://ollama.com
ollama pull llama3.2
ollama serve
```

### 3. Execute o pipeline
```bash
python run.py
```

### 4. Verifique os outputs
```
output/
├── cobranca_Hospital_São_Lucas.xlsx
├── cobranca_Clínica_Bem_Estar.xlsx
├── cobranca_Centro_Médico_Alpha.xlsx
└── emails_cobranca.txt
```

## Estrutura do projeto

```
labtech-financeiro/
├── run.py                   # entrypoint único
├── requirements.txt
├── data/
│   ├── exames.csv           # produção do mês
│   ├── contratos.csv        # preços por cliente
│   └── pagamentos.csv       # pagamentos recebidos
├── modules/
│   ├── billing.py           # CSV → Excel formatado
│   ├── reconciliacao.py     # cruza cobranças x pagamentos
│   └── cobranca_email.py    # Ollama → email de cobrança
└── output/                  # gerado automaticamente
```

## Dados de entrada esperados

**exames.csv** — produção do mês
| cliente | cnpj | exame | quantidade | data |

**contratos.csv** — tabela de preços negociados
| cliente | exame | preco_unitario |

**pagamentos.csv** — baixas recebidas
| cliente | valor_pago | data_pagamento | referencia |
