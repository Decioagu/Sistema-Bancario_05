# ========================= CAMINHO ARQUIVO SQLite ==============================
from pathlib import Path # Pasta

# Criando uma engine para um banco SQLite (ou pode ser MySQL, PostgreSQL etc.)
caminho_do_arquivo = Path(__file__).parent.parent

# ======================= CONEXÃO BANCO DE DADOS ===============================
from sqlalchemy.ext.declarative import declarative_base # Base do Banco de Dados

# Definição direta da URL do Banco de Dados
DB_URL: str = f"sqlite+aiosqlite:///{caminho_do_arquivo}/banco_api.db" ### SQLite

DBBaseModel = declarative_base() # Base do Banco de Dados

# ========================= SESSÃO BANCO DE DADOS =============================
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine

# conexão do Banco de Dados (ENDEREÇO BANCO DE DADOS)
engine: AsyncEngine = create_async_engine(DB_URL, echo=False) 

# Cria sessão de Banco de Dados assíncrono (INTERAÇÃO)
Session: AsyncSession = sessionmaker(
    autocommit=False, # não faz "commit" automaticamente
    autoflush=False, # não executar consulta automáticas 
    expire_on_commit=False, # sessão não aspirá apos "commit"
    class_=AsyncSession, #  sessão assíncrono
    bind=engine # ativa conexão com o banco de dados
)
# ================= SESSÃO COMMIT (ABERTURA E FECHAMENTO) ======================
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager ###

'''
@asynccontextmanager é um decorador que transforma uma função com async def e yield 
em um gerenciador de contexto assíncrono compatível com async with, quado não se utiliza
Depends() do FastAPI na funções. 

Exp:
    async def get(db: AsyncSession = Depends(get_session)):
    
Em FastAPI, o Depends() é usado para injeção de dependência juntamente com as rotas, uma técnica que 
permite reutilizar lógica comum (como autenticação, conexão com Banco de Dados, validação, etc.) 
em múltiplos endpoints de forma limpa e organizada.
'''

# Consulta no Banco de Dados
async def get_session() -> AsyncSession:
    async with Session() as session:
        yield session
        
# ========================= ROTAS API (RECURSOS) ===============================
from fastapi.templating import Jinja2Templates # Templates
import os 

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # caminho

### Certifique-se de que o caminho está correto
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates")) 

### Certifique-se de que o caminho está correto
media = os.path.join(BASE_DIR, "media") 

from typing import ClassVar # Anotações
from pydantic_settings import BaseSettings # Configurações

# Gerenciar configurações de aplicativos
class Settings(BaseSettings):
    TEMPLATES: ClassVar[Jinja2Templates] = templates  # anotação templates
    MEDIA: ClassVar[str] = media # anotação rota
    SECRET_KEY: str = "tMhSB1OGVAQei3NP5Dho6H63_IhTbyPkFlsCwC6L-bE" ### Chave
    ALGORITHM: str = "HS256" # Algoritmo
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30 ### Tempo de expiração do token (minutos)

    # Configurações do Banco de Dados
    class Config:
        case_sensitive = True # Caso sensitivo

# Cria uma instância de conexão Banco de Dados
settings = Settings()
