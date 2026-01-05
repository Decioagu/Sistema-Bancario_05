from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from core.configs import DBBaseModel # Configuração do Banco de Dados

# BaseModel para a transação
class TransacaoModel(DBBaseModel):
    __tablename__ = "transacoes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tipo_de_transacao: Mapped[str] = mapped_column(String(10), nullable=False)
    valor: Mapped[int] = mapped_column(Integer, nullable=False)
    conta_numero_da_conta: Mapped[int] = mapped_column(Integer, ForeignKey("contas.numero_da_conta"), nullable=False) # Chave Estrangeira
