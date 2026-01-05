from pydantic import BaseModel, Field

# BaseModel para contas
class ContaBaseSchema(BaseModel):
    numero_da_conta: int
    agencia: str = Field(default="0001", max_length=4)
    saldo: int = Field(default=0, ge=0)
    limite_valor: int = Field(default=500, ge=0)
    limite_saques: int = Field(default=3, ge=0)
    cliente_cpf: str = Field(min_length=11, max_length=11)
    senha: str = Field(max_length=6)

# Criar Conta
class ContaCreateSchema(BaseModel):
    cliente_cpf: str = Field(min_length=11, max_length=11)
    senha: str = Field(max_length=6)
 
# Deposito e Saque
class ContaTransacaoSchema(BaseModel):
    valor: int = Field(gt=0)
 
# Login
class ContaLoginSchema(BaseModel):
    cliente_cpf: str = Field(min_length=11, max_length=11)
    numero_da_conta: int
    senha: str
