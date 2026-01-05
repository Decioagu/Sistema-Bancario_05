from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from core.configs import get_session # Consultar Banco de dados
from core.deps import get_current_user # Verificar token (Consultar Banco de dados)

from models.transacoes_model import TransacaoModel
from models.contas_model import ContaModel
from schemas.transacao_schema import TransacaoExtratoSchema

router = APIRouter(prefix="/transacoes", tags=["Transações"]) # Prefixo das rotas

# EXTRATO
@router.get("/extrato", response_model=TransacaoExtratoSchema, status_code=status.HTTP_200_OK)
async def extrato(
    conta: ContaModel = Depends(get_current_user),  # 🔐 conta autenticada
    db: AsyncSession = Depends(get_session)         # 🗄️ sessão do banco
):
    # 1️⃣ Listar transações
    result = await db.execute(
        select(TransacaoModel)
        .where(TransacaoModel.conta_numero_da_conta == conta.numero_da_conta)
        .order_by(TransacaoModel.id.desc()) # Ordem decrescente
    )

    # 2️⃣ Retorno
    transacoes = result.scalars().all()

    # Resposta sem "response_model" (Resposta personalizada)
    return {
        "mensagem": "Extrato realizado com sucesso",
        "numero_da_conta": conta.numero_da_conta,
        "agencia": conta.agencia,
        "cpf": conta.cliente_cpf,
        "extrato": transacoes
    }
