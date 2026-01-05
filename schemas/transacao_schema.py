from pydantic import BaseModel
from typing import List

# BaseModel para transações
class TransacaoResponseSchema(BaseModel):
    tipo_de_transacao: str
    valor: int

    class Config:
        from_attributes = True

# Exibir extrato
class TransacaoExtratoSchema(BaseModel):
    numero_da_conta: int
    agencia: str
    cpf: str
    extrato: List[TransacaoResponseSchema]
