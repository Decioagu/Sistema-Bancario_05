import sys
import os

# ----------------------------- GERAR TABELAS NO BANCO DE DADOS -----------------------------

# Adicionar o caminho do diretório pai ao sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.configs import engine, DBBaseModel ### Configuração do Banco de Dados

# Cria as tabelas no banco de dados
async def create_tables() -> None:

    # Importando modelos antes da criação das tabelas
    import models.__all_models

    print('Criando as tabelas no banco de dados...')

    async with engine.begin() as conn:
        print(DBBaseModel.metadata.tables.keys()) # Exibir nome da tabela (.\models\curso_model.py)
        await conn.run_sync(DBBaseModel.metadata.drop_all) # Apagar Tabela
        await conn.run_sync(DBBaseModel.metadata.create_all) # Criar Tabela

    await engine.dispose() # Fechar conexão
    
    print('Tabelas criadas com sucesso...')

# Executar a função
if __name__ == '__main__':
    import asyncio
    asyncio.run(create_tables())

'''
Execute o arquivo para criar as tabelas no banco de dados
''' 
