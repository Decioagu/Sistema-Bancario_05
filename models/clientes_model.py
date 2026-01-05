
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String
from typing import List

from core.configs import DBBaseModel # Configuração do Banco de Dados

from models.contas_model import ContaModel # Importando Contas

# BaseModel para o cliente
class ClienteModel(DBBaseModel):
    __tablename__ = 'clientes'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(150), default="Anonimo", nullable=False)
    cpf: Mapped[str] = mapped_column(String(11), nullable=False, unique=True, index=True)

    # Vínculo reverso
    contas: Mapped[List["ContaModel"]] = relationship(
    "ContaModel",
    lazy="selectin"
    )

'''
O relationship() serve somente no lado Python (ORM).
Ele cria um vínculo lógico entre as classes, permitindo acessar dados relacionados como atributos.
'''