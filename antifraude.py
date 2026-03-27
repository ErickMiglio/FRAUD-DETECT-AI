"""
Módulo de Detecção de Fraude
===========================

Este módulo contém a lógica principal de análise de risco para transações.
Implementa um sistema de pontuação baseado em regras para classificar
transações como "ok", "suspeito" ou "fraude".

Arquitetura preparada para futura integração com IA/LLMs:
- As regras atuais podem ser substituídas por modelos de ML
- O sistema de pontuação pode ser complementado com scoring de IA
- Estrutura modular permite fácil integração com APIs de LLM

Futuras integrações possíveis:
1. Machine Learning: Substituir regras por modelos treinados
2. LLM: Análise semântica de descrições de transação
3. OCR: Validação de documentos anexados
4. Graph Neural Networks: Detecção de padrões em redes de transações
"""

from typing import Dict, Any
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AnalisadorRisco:
    """
    Analisador de risco baseado em regras.
    
    Preparado para futura integração com IA, onde as regras
    poderão ser substituídas ou complementadas por modelos de ML.
    """
    
    LIMITE_VALOR_ALTO = 10000.0
    LIMITE_TENTATIVAS_ALTAS = 5
    
    PONTOS_POR_VALOR_ALTO = 30
    PONTOS_POR_TENTATIVAS = 20
    
    LIMITE_FRAUDE = 50
    LIMITE_SUSPEITO = 20
    
    def __init__(self):
        """Inicializa o analisador de risco."""
        logger.info("AnalisadorRisco inicializado")
    
    def calcular_pontuacao(self, valor: float, tentativas: int) -> int:
        """
        Calcula pontuação de risco baseada em regras.
        
        Args:
            valor: Valor da transação
            tentativas: Número de tentativas/erros
            
        Returns:
            Pontuação de risco (maior = mais arriscado)
            
        Integração futura com IA:
        - Substituir por modelo de ML que analise padrões
        - Usar LLM para analisar contexto da transação
        - Combinar múltiplos sinais de risco
        """
        pontos = 0
        
        if valor > self.LIMITE_VALOR_ALTO:
            pontos += self.PONTOS_POR_VALOR_ALTO
            logger.info(f"Valor alto detectado: {valor} (+{self.PONTOS_POR_VALOR_ALTO} pontos)")
        
        if tentativas > self.LIMITE_TENTATIVAS_ALTAS:
            pontos += self.PONTOS_POR_TENTATIVAS
            logger.info(f"Tentativas elevadas: {tentativas} (+{self.PONTOS_POR_TENTATIVAS} pontos)")
        
        logger.info(f"Pontuação total: {pontos}")
        return pontos
    
    def classificar(self, valor: float, tentativas: int) -> str:
        """
        Classifica a transação com base na pontuação de risco.
        
        Args:
            valor: Valor da transação
            tentativas: Número de tentativas/erros
            
        Returns:
            Classificação: "ok", "suspeito" ou "fraude"
            
        Exemplo de integração futura com LLM:
        ```python
        # Análise semântica com LLM
        prompt = f"Analise se esta transação é fraudulenta:
        valor={valor}, tentativas={tentativas}"
        analise_llm = await chamar_llm(prompt)
        # Combinar resultado das regras com análise do LLM
        ```
        """
        pontuacao = self.calcular_pontuacao(valor, tentativas)
        
        if pontuacao >= self.LIMITE_FRAUDE:
            logger.warning(f"FRAUDE detectada - Valor: {valor}, Tentativas: {tentativas}")
            return "fraude"
        
        if pontuacao >= self.LIMITE_SUSPEITO:
            logger.warning(f"SUSPEITO detectado - Valor: {valor}, Tentativas: {tentativas}")
            return "suspeito"
        
        logger.info(f"OK - Transação aprovada - Valor: {valor}, Tentativas: {tentativas}")
        return "ok"


def verificar_transacao(valor: float, tentativas: int) -> Dict[str, Any]:
    """
    Função principal para verificar uma transação.
    
    Args:
        valor: Valor da transação
        tentativas: Número de tentativas falhas
        
    Returns:
        Dicionário com resultado da análise
        
    Preparado para integração futura:
    - Chamar APIs de ML para scoring adicional
    - Consultar banco de dados de fraudes conhecidas
    - Analisar padrões com algoritmos de detecção de anomalias
    """
    analisador = AnalisadorRisco()
    resultado = analisador.classificar(valor, tentativas)
    
    return {
        "resultado": resultado,
        "valor": valor,
        "tentativas": tentativas,
        "pontuacao": analisador.calcular_pontuacao(valor, tentativas)
    }
