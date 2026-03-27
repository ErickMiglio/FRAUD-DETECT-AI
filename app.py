"""
API de Detecção de Fraude
=========================

API RESTful construída com FastAPI para análise de risco
de transações financeiras.

Endpoints:
- POST /verificar: Analisa risco de uma transação
- GET /health: Verifica status da API
- GET /docs: Documentação automática (Swagger UI)

Preparado para integração com IA/LLMs:
- Endpoint adicional para análise com LLM (futuro)
- Webhooks para modelos de ML
- Integração com serviços de scoring externo
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, field_validator
from typing import Optional, Dict, Any
import logging
from datetime import datetime

from antifraude import verificar_transacao
from crawler import extrair_titulo_pagina

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="API de Detecção de Fraude",
    description="""
    Sistema de análise de risco para transações.
    
    ## Funcionalidades
    - Análise de risco baseada em regras
    - Classificação: ok, suspeito ou fraude
    - Preparado para integração com IA/LLMs
    
    ## Integrações Futuras Planejadas
    - Machine Learning para scoring avanzado
    - Análise semântica com LLMs
    - Detecção de anomalias
    - OCR para validação de documentos
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


class TransacaoRequest(BaseModel):
    """
    Modelo de requisição para verificação de transação.
    
    Preparado para expansão com campos adicionais:
    - dados do cliente
    - histórico de transações
    - informações do dispositivo
    - geolocalização
    """
    valor: float = Field(..., gt=0, description="Valor da transação")
    tentativas: int = Field(default=0, ge=0, description="Número de tentativas falhas")
    
    @field_validator("valor")
    @classmethod
    def validar_valor(cls, v):
        if v <= 0:
            raise ValueError("Valor deve ser maior que zero")
        return v
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "valor": 1500.00,
                    "tentativas": 2
                }
            ]
        }
    }


class TransacaoResponse(BaseModel):
    """Modelo de resposta para verificação de transação."""
    resultado: str
    valor: float
    tentativas: int
    pontuacao: int
    timestamp: str
    mensagem: Optional[str] = None


class HealthResponse(BaseModel):
    """Modelo de resposta para health check."""
    status: str
    timestamp: str
    versao: str


@app.get("/", tags=["Raiz"])
async def raiz():
    """
    Endpoint raiz com informações da API.
    """
    return {
        "mensagem": "API de Detecção de Fraude",
        "versao": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", response_model=HealthResponse, tags=["Saúde"])
async def health_check():
    """
    Verifica o status de saúde da API.
    
    Returns:
        Status atual da aplicação
    """
    logger.info("Health check solicitado")
    return HealthResponse(
        status="online",
        timestamp=datetime.now().isoformat(),
        versao="1.0.0"
    )


@app.post(
    "/verificar",
    response_model=TransacaoResponse,
    tags=["Análise"],
    summary="Verificar risco de transação",
    description="""
    Analisa uma transação e retorna o nível de risco.
    
    ## Lógica de análise:
    - **ok**: Transação normal (pontuação < 20)
    - **suspeito**: Requer atenção (pontuação 20-49)
    - **fraude**: Alta probabilidade de fraude (pontuação >= 50)
    
    ## Fatores de risco:
    - Valor alto (> R$ 10.000)
    - Muitas tentativas falhas (> 5)
    
    ## Preparado para integração com IA:
    - Scoring adicional com modelos de ML
    - Análise contextual com LLM
    - Detecção de padrões em tempo real
    """
)
async def verificar_transacao_endpoint(transacao: TransacaoRequest):
    """
    Endpoint principal para verificação de risco de transação.
    
    Args:
        transacao: Dados da transação a ser analisada
        
    Returns:
        Resultado da análise de risco
        
    Expansões futuras com IA:
    ```python
    # Exemplo de integração com LLM (futuro)
    async def analisar_com_llm(transacao):
        prompt = f"Analise se esta transação é fraudulenta:
        valor={transacao.valor}, tentativas={transacao.tentativas}"
        return await chamar_llm(prompt)
    ```
    """
    logger.info(f"Iniciando análise - Valor: {transacao.valor}, Tentativas: {transacao.tentativas}")
    
    try:
        resultado = verificar_transacao(
            valor=transacao.valor,
            tentativas=transacao.tentativas
        )
        
        mensagens = {
            "ok": "Transação aprovada com sucesso",
            "suspeito": "Transação requer atenção adicional",
            "fraude": "Transação bloqueada por risco elevado"
        }
        
        response = TransacaoResponse(
            resultado=resultado["resultado"],
            valor=resultado["valor"],
            tentativas=resultado["tentativas"],
            pontuacao=resultado["pontuacao"],
            timestamp=datetime.now().isoformat(),
            mensagem=mensagens.get(resultado["resultado"])
        )
        
        logger.info(f"Análise concluída - Resultado: {resultado['resultado']}")
        return response
    
    except Exception as e:
        logger.error(f"Erro durante análise: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao processar transação"
        )


@app.get(
    "/extrair-titulo/{url:path}",
    tags=["Crawler"],
    summary="Extrair título de página web"
)
async def extrair_titulo(url: str):
    """
    Endpoint para testar extração de título de página web.
    
    Útil para futuras integrações de busca de dados externos.
    
    Args:
        url: URL da página (codificada)
        
    Returns:
        Título extraído da página
    """
    logger.info(f"Solicitação de extração de título: {url}")
    
    titulo = extrair_titulo_pagina(url)
    
    if titulo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Não foi possível extrair o título"
        )
    
    return {
        "url": url,
        "titulo": titulo
    }


@app.post(
    "/verificar-avancado",
    tags=["Análise"],
    summary="Verificação avançada com dados externos"
)
async def verificar_avancado(transacao: TransacaoRequest):
    """
    Endpoint de verificação avançada.
    
    PREPARADO PARA INTEGRAÇÃO COM IA:
    - Análise de dados históricos do cliente
    - Consulta a bases de dados de fraude
    - Scoring com modelos de Machine Learning
    - Análise semântica com LLM
    
    Este endpoint está pronto para expansão futura.
    """
    logger.info(f"Verificação avançada iniciada")
    
    resultado_basico = verificar_transacao(
        valor=transacao.valor,
        tentativas=transacao.tentativas
    )
    
    return {
        "resultado": resultado_basico["resultado"],
        "valor": transacao.valor,
        "tentativas": transacao.tentativas,
        "pontuacao": resultado_basico["pontuacao"],
        "analise_ia": "Em desenvolvimento",
        "timestamp": datetime.now().isoformat(),
        "mensagem": "Verificação básica concluída. Análise avançada com IA em desenvolvimento."
    }
