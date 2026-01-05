from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from core.configs import get_session # Consultar Banco de dados

from models.clientes_model import ClienteModel
from schemas.clientes_schema import ClienteCreateSchema, ClienteResponseSchema

router = APIRouter(prefix="/clientes", tags=["Clientes"]) # Prefixo das rotas

# CRIAR CLIENTE
@router.post("/", response_model=ClienteResponseSchema, status_code=status.HTTP_201_CREATED)
async def criar_cliente(cliente: ClienteCreateSchema, db: AsyncSession = Depends(get_session)):

    # 1️⃣ Verificar se CPF já existe
    query = select(ClienteModel).filter_by(cpf=cliente.cpf)
    result = await db.execute(query)
    cpf_existente = result.scalar_one_or_none()

    if cpf_existente:
        raise HTTPException(
            status_code=400,
            detail="Já existe cliente com esse CPF!"
        )
    
    # 2️⃣ Criar cliente
    novo_cliente = ClienteModel(
        nome=cliente.nome,
        cpf=cliente.cpf
    )

    # 3️⃣ Salvar no banco
    db.add(novo_cliente)
    await db.commit()
    await db.refresh(novo_cliente) # Atualizar o id
    return novo_cliente

# LISTAR CLIENTES
@router.get("/", response_model=list[ClienteResponseSchema], status_code=status.HTTP_200_OK)
async def listar_clientes(db: AsyncSession = Depends(get_session)):

    # 1️⃣ Listar clientes
    result = await db.execute(select(ClienteModel))

    # Usar unique() para evitar duplicatas devido "relationships"
    return result.unique().scalars().all()
