from pydantic import BaseModel, Field, field_validator
import re

# Restringir dados do clientes para criação
class ClienteCreateSchema(BaseModel):
    nome: str = Field(min_length=1, max_length=150)
    cpf: str = Field(min_length=11, max_length=11)

    @field_validator("cpf") # Validador
    @classmethod # Classe
    def validar_cpf(cls, value: str) -> str:
        # Remove qualquer caractere que não seja número
        cpf = re.sub(r"\D", "", value)

        if len(cpf) != 11:
            raise ValueError("CPF deve conter exatamente 11 dígitos")

        if cpf == cpf[0] * 11:
            raise ValueError("CPF inválido")

        return cpf

# Exibir dados do clientes
class ClienteResponseSchema(BaseModel):
    id: int
    nome: str
    cpf: str

    class Config:
        from_attributes = True
