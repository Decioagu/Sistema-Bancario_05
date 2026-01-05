from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from fastapi import Depends

from core.security import verificar_senha # Verificar hash da senha
from core.configs import get_session, settings # Consultar Banco de dados

from models.contas_model import ContaModel ### Modelagem autenticada

# Endpoint para autenticação token (rota)
oauth2_schema = OAuth2PasswordBearer(tokenUrl=f"contas/login") ### endpoint de autenticação

# --------------------------- AUTENTICAR USUÁRIO E SENHA (auth.py) ----------------------------------
async def autenticar(cpf: str, senha: str, db: AsyncSession = Depends(get_session)) -> Optional[ContaModel]: ### Função
    async with db as session:
        query = select(ContaModel).filter(ContaModel.cliente_cpf == cpf) ### Filtra
        result = await session.execute(query) # Executa Banco de Dados
        usuario: ContaModel = result.scalars().unique().one_or_none() ### Extrai

        # Se usuário não existir
        if not usuario:
            return None

        # Se senha não existir |  verificar_senha(senha envia, senha do banco)
        if not verificar_senha(senha, usuario.senha): # security
            return None

        return usuario

# --------------------------- CRIAR TOKEN DE ACESSO (auth.py) ----------------------------------
from datetime import datetime, timedelta
from jose import jwt
from pytz import timezone

# Função (CRIAR TOKEN JWT)
def criar_token_acesso(sub: str) -> str:

    # https://jwt.io
    
    payload = {} # O payload é um dicionário que contém informações sobre o token, de acordo com o padrão JWT

    sp = timezone('America/Sao_Paulo') # Horário Global de São Paulo

    # configs.py
    token_expire_minutes = settings.ACCESS_TOKEN_EXPIRE_MINUTES
    secret_key = settings.SECRET_KEY
    algorithm = settings.ALGORITHM

    # expira = hora SP + configs.py(ACCESS_TOKEN_EXPIRE_MINUTES)
    expira = datetime.now(tz=sp) + timedelta(minutes=token_expire_minutes)

    # Campo de autenticação (https://datatracker.ietf.org/doc/html/rfc7519#section-4.1.3)

    payload["type"] = 'access_token' # Pode ser "access" (token de acesso) ou "refresh" (token de renovação).

    payload["exp"] = expira # Define a data e hora de expiração do token.

    payload["iat"] = datetime.now(tz=sp) # Representa o horário que o token foi criado

    payload["sub"] = str(sub) # Define o identificador do usuário (geralmente o ID ou nome do usuário autenticado)

    # biblioteca(Dicionário, configs.py(JWT_SECRET), algorithm=configs.py(ALGORITHM))
    return jwt.encode(payload, secret_key, algorithm=algorithm) # Codificar autenticação JWT