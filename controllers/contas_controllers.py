from fastapi import APIRouter, Depends, HTTPException, status, Form
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from core.configs import get_session # Consultar Banco de dados
from core.security import gerar_hash_senha, verificar_senha # Gerar hash da senha e verificar hash da senha
from core.auth import criar_token_acesso # Criar token
from core.deps import get_current_user # Verificar token (Consultar Banco de dados)

from models.clientes_model import ClienteModel
from models.contas_model import ContaModel
from models.transacoes_model import TransacaoModel
from schemas.contas_schema import ContaCreateSchema, ContaTransacaoSchema, ContaLoginSchema

router = APIRouter(prefix="/contas", tags=["Contas"]) # Prefixo das rotas

# CRIAR CONTA
@router.post("/", status_code=status.HTTP_201_CREATED)
async def criar_conta(
    conta: ContaCreateSchema,
    db: AsyncSession = Depends(get_session)
):
    # 1️⃣ Buscar cliente pelo CPF
    result = await db.execute(
        select(ClienteModel).where(ClienteModel.cpf == conta.cliente_cpf)
    )
    cliente = result.scalars().one_or_none() # Um ou nenhum

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado"
        )
    
    # 2️⃣ Gerador numero da conta (conforme tamanho do banco de dados)
    query = select(ContaModel)
    result = await db.execute(query)
    contas = result.scalars().all()
    numero_da_conta = len(contas) + 1


    # 2️⃣ Criar conta 
    nova_conta = ContaModel(
        numero_da_conta=numero_da_conta,
        senha=gerar_hash_senha(conta.senha), # Gerar hash da senha
        cliente_cpf=cliente.cpf
    )

    # 3️⃣ Salvar conta
    db.add(nova_conta)
    await db.commit()
    await db.refresh(nova_conta)

    # Resposta sem "response_model" (Resposta personalizada)
    return {
        "mensagem": "Conta criada com sucesso",
        "numero_da_conta": nova_conta.numero_da_conta,
        "agencia": nova_conta.agencia,
        "cpf": nova_conta.cliente_cpf,
        "saldo": nova_conta.saldo
    }

# LOGIN DE ACESSO PARA CONTA
@router.post("/login", status_code=status.HTTP_200_OK)
async def login(
    dados: ContaLoginSchema,
    db: AsyncSession = Depends(get_session)
):
    # 1️⃣ Buscar conta específica
    result = await db.execute(
        select(ContaModel).where(
            ContaModel.cliente_cpf == dados.cliente_cpf,
            ContaModel.numero_da_conta == dados.numero_da_conta
        )
    )
    conta = result.scalars().one_or_none()

    # 2️⃣ Validar credenciais
    if not conta or not verificar_senha(dados.senha, conta.senha):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="CPF, número da conta ou senha inválidos"
        )
        

    # 3️⃣ Criar token JWT (CPF + CONTA)
    access_token = criar_token_acesso(
        sub=f"{conta.cliente_cpf}:{conta.numero_da_conta}"
    )

    # 4️⃣ Retorno Token de acesso
    return {
        "access_token": access_token,  
        "token_type": "bearer"
    }

# DEPOSITAR
@router.post("/depositar", status_code=status.HTTP_201_CREATED)
async def depositar(
    dados: ContaTransacaoSchema,
    conta: ContaModel = Depends(get_current_user),  # 🔐 conta autenticada
    db: AsyncSession = Depends(get_session)         # 🗄️ sessão do banco
):
    # 1️⃣ Atualizar saldo da conta autenticada
    conta.saldo += dados.valor

    # 2️⃣ Registrar transação
    transacao = TransacaoModel(
        tipo_de_transacao="deposito",
        valor=dados.valor,
        conta_numero_da_conta=conta.numero_da_conta
    )

    # 3️⃣ Salvar transação
    db.add(transacao)
    await db.commit()
    await db.refresh(conta) # Atualizar o saldo

    # Resposta sem "response_model" (Resposta personalizada)
    return {
        "mensagem": "Depósito realizado com sucesso",
        "numero_da_conta": conta.numero_da_conta,
        "agencia": conta.agencia,
        "cpf": conta.cliente_cpf,
        "saldo": conta.saldo
    }


# SAQUE
@router.post("/sacar", status_code=status.HTTP_201_CREATED)
async def sacar(
    dados: ContaTransacaoSchema,
    conta: ContaModel = Depends(get_current_user),  # 🔐 conta autenticada
    db: AsyncSession = Depends(get_session)         # 🗄️ sessão do banco
):
    # 1️⃣ Validar valor
    if dados.valor <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Valor inválido para saque"
        )

    # 2️⃣ Verificar saldo suficiente
    if conta.saldo < dados.valor:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Saldo insuficiente"
        )

    # 3️⃣ Atualizar saldo da conta autenticada
    conta.saldo -= dados.valor

    # 4️⃣ Registrar transação
    transacao = TransacaoModel(
        tipo_de_transacao="saque",
        valor=dados.valor,
        conta_numero_da_conta=conta.numero_da_conta
    )

    # 5️⃣ Salvar transação
    db.add(transacao)
    await db.commit()
    await db.refresh(conta)

    # Resposta sem "response_model" (Resposta personalizada)
    return {
        "mensagem": "Saque realizado com sucesso",
        "numero_da_conta": conta.numero_da_conta,
        "agencia": conta.agencia,
        "cpf": conta.cliente_cpf,
        "saldo": conta.saldo
    }
