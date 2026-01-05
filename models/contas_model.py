from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, ForeignKey
from typing import List

from core.configs import DBBaseModel # Configuração do Banco de Dados

from models.transacoes_model import TransacaoModel # Importando transações

# BaseModel para o Conta
class ContaModel(DBBaseModel):
    __tablename__ = 'contas'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    numero_da_conta: Mapped[int] = mapped_column(Integer, nullable=False, autoincrement=True)
    agencia: Mapped[str] = mapped_column(String(4), default="0001" ,nullable=False)
    saldo: Mapped[int] = mapped_column(Integer, default=0,nullable=False)
    senha: Mapped[str] = mapped_column(String(6), nullable=False)
    limite_valor: Mapped[int] = mapped_column(Integer, default=500 ,nullable=False)
    limite_saques: Mapped[int] = mapped_column(Integer, default=3 ,nullable=False)
    cliente_cpf: Mapped[str] = mapped_column(String(11), ForeignKey('clientes.cpf'), nullable=False) # Chave Estrangeira

    # Vínculo reverso
    transacoes: Mapped[List[TransacaoModel]] = relationship(
        "TransacaoModel",
        lazy="selectin"
    )

'''
O relationship() serve somente no lado Python (ORM).
Ele cria um vínculo lógico entre as classes, permitindo acessar dados relacionados como atributos.
'''