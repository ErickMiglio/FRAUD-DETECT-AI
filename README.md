# 🔒 API de Detecção de Fraude

Sistema de análise de risco para transações financeiras, construído com Python e FastAPI. O projeto segue boas práticas de desenvolvimento e é preparado para futura integração com Inteligência Artificial e LLMs.

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📋 Descrição

Esta API recebe dados de transações e retorna uma análise de risco classificando como:
- ✅ **ok** - Transação normal
- ⚠️ **suspeito** - Requer atenção
- ❌ **fraude** - Alta probabilidade de fraude

## 🛠️ Tecnologias

- **Python 3.12** - Linguagem principal
- **FastAPI** - Framework web moderno e performático
- **Pydantic** - Validação de dados
- **Uvicorn** - Servidor ASGI
- **Requests** - Requisições HTTP
- **BeautifulSoup4** - Web scraping
- **Docker** - Containerização

---

## 🐳 Como Instalar e Usar com Docker

### Pré-requisitos

- [Docker](https://docs.docker.com/get-docker/) instalado
- [Docker Compose](https://docs.docker.com/compose/install/) instalado

### Instalação do Docker (se necessário)

**Ubuntu/Debian:**
```bash
# Atualizar repositórios
sudo apt update

# Instalar dependências
sudo apt install -y apt-transport-https ca-certificates curl software-properties-common

# Adicionar chave GPG do Docker
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

# Adicionar repositório Docker
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Instalar Docker
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io

# Iniciar serviço Docker
sudo systemctl start docker
sudo systemctl enable docker

# Adicionar usuário ao grupo docker (reinicie o terminal após)
sudo usermod -aG docker $USER
```

**Windows/Mac:**
Baixe e instale o [Docker Desktop](https://www.docker.com/products/docker-desktop) pelo site oficial.

### Verificar Instalação

```bash
docker --version
docker compose version
```

### Executar o Projeto com Docker

1. Clone o repositório:
```bash
git clone <repositorio>
cd FRAUD_DETECT_AI
```

2. Inicie os containers:
```bash
docker compose up --build -d
```

3. Verifique se está rodando:
```bash
docker compose ps
```

4. A API estará disponível em: `http://localhost:8000`

### Comandos Úteis Docker

```bash
# Iniciar containers
docker compose up -d

# Parar containers
docker compose down

# Ver logs
docker compose logs -f

# Rebuild (reconstruir imagem)
docker compose build --no-cache
```

---

## 💻 Executar Sem Docker (Alternativo)

Se preferir executar diretamente com Python:

1. Clone o repositório:
```bash
git clone <repositorio>
cd FRAUD_DETECT_AI
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Inicie o servidor:
```bash
uvicorn app:app --reload
```

---

## 📡 Endpoints

### POST /verificar
Analisa risco de uma transação.

**Requisição:**
```json
{
  "valor": 1500.00,
  "tentativas": 2
}
```

**Resposta:**
```json
{
  "resultado": "ok",
  "valor": 1500.0,
  "tentativas": 2,
  "pontuacao": 0,
  "timestamp": "2024-01-15T10:30:00",
  "mensagem": "Transação aprovada com sucesso"
}
```

### GET /health
Verifica status da API.

### GET /extrair-titulo/{url}
Extrai título de página web (teste de crawler).

---

## 📊 Lógica de Análise

### Sistema de Pontuação
| Condição | Pontos |
|----------|--------|
| Valor > R$ 10.000 | +30 |
| Tentativas > 5 | +20 |

### Classificação
| Pontuação | Resultado |
|-----------|-----------|
| 0-19 | ok |
| 20-49 | suspeito |
| 50+ | fraude |

---

## 📁 Estrutura do Projeto

```
FRAUD_DETECT_AI/
├── app.py              # API principal (FastAPI)
├── antifraude.py       # Lógica de detecção de fraude
├── crawler.py          # Script de coleta de dados
├── requirements.txt   # Dependências
├── Dockerfile         # Configuração Docker
├── docker-compose.yml # Orquestração Docker
└── README.md          # Documentação
```

---

## 🧠 Integrações Futuras com IA

O projeto está estruturado para facilitar a integração com IA:

### 1. Machine Learning
- Substituir regras por modelos treinados (Random Forest, XGBoost)
- Detecção de anomalias com Isolation Forest

### 2. LLMs (Large Language Models)
- Análise semântica de descrições de transações
- Geração de explicações para decisões

### 3. OCR
- Validação de documentos anexados
- Verificação de identidade

### 4. Graph Neural Networks
- Detecção de padrões em redes de transações

---

## 🔧 Exemplos de Uso

```bash
# Verificar transação (fraude)
curl -X POST "http://localhost:8000/verificar" \
  -H "Content-Type: application/json" \
  -d '{"valor": 15000.00, "tentativas": 6}'

# Verificar transação (ok)
curl -X POST "http://localhost:8000/verificar" \
  -H "Content-Type: application/json" \
  -d '{"valor": 500.00, "tentativas": 1}'

# Health check
curl "http://localhost:8000/health"

# Verificação avançada
curl -X POST "http://localhost:8000/verificar-avancado" \
  -H "Content-Type: application/json" \
  -d '{"valor": 5000.00, "tentativas": 3}'
```

Documentação interativa: `http://localhost:8000/docs`

---

## 📝 Licença

MIT License
