from fastapi import status, Depends, HTTPException
from pydantic import BaseModel
from jose import JWTError, jwt
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional


from core.configs import get_session, settings # Consultar Banco de dados
from core.auth import oauth2_schema # Autenticação

from models.contas_model import ContaModel ### Modelagem autenticada

### class auxiliar para identificação do id do usuário
class TokenData(BaseModel):
    cpf: str = None,
    numero_da_conta: int = None

### Dependência (VERIFICAR SENHA E USUÁRIO)
async def get_current_user(db: AsyncSession = Depends(get_session), token: str = Depends(oauth2_schema)) -> ContaModel: ### Dependência
   
    # Exceção ...
    credential_exception: HTTPException = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Não foi possível autenticar a credencial',
        headers={"WWW-Authenticate": "Bearer"},
    )

    # configs.py
    secret_key = settings.SECRET_KEY
    algorithm = settings.ALGORITHM

    try:
        # Decodificar autenticação JWT
        payload = jwt.decode(
            token, # Senha do Banco de Dados
            secret_key, # configs.py(JWT_SECRET) | Chave
            algorithms=[algorithm], # Algorithm=configs.py(ALGORITHM) | hashing 
            options={"verify_aud": False} # Parâmetro extra não obrigatório
        )

        # Buscar Token decodificada (no campo "sub" do token)
        sub = payload.get("sub")
        if not sub:
            raise credential_exception

        ### Comparar Token
        cpf, numero_da_conta = sub.split(":") ### Sub = CPF + Número da Conta
        token_data = TokenData(
            cpf=cpf,
            numero_da_conta=numero_da_conta
        )

    except JWTError:
        raise credential_exception # Exceção ...

    ### Buscar conta específica
    result = await db.execute(
        select(ContaModel).where(
            ContaModel.cliente_cpf == token_data.cpf,
            ContaModel.numero_da_conta == token_data.numero_da_conta
        )
    )
    conta = result.scalars().one_or_none()

    if not conta:
        raise credential_exception # Exceção ...

    return conta

