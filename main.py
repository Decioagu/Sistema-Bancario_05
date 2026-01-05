from fastapi import FastAPI

import sys 
import os 
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__)))) # caminho absoluto do diretório
from controllers import clientes_controllers
from controllers import contas_controllers
from controllers import transacoes_controllers

# from views import home_view

app = FastAPI(title="Sistema Bancário API com Auth") # Instância FastAPI

# ================================ ACESSO AS ROTAS ====================================
# rota (home)
@app.get('/', description='Retorna uma mensagem', summary='Documento', tags=["Documentação"])
async def index(): # recurso GET
   return {"http://127.0.0.1:8000/docs"}

app.include_router(clientes_controllers.router) # Inclui o roteador de rotas
app.include_router(contas_controllers.router) # Inclui o roteador de rotas
app.include_router(transacoes_controllers.router) # Inclui o roteador de rotas

# ================================ CAMINHO DA URL ====================================
from fastapi.staticfiles import StaticFiles
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) # caminho absoluto
# print(f'main.py >>> {BASE_DIR}')

# Arquivos estáticos da pasta "Aula_26/static"
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")
# ===================================================================================

if __name__ == '__main__':
    import uvicorn

    uvicorn.run(app="main:app", host="0.0.0.0", port=8000, log_level='info', reload=True)
# .\venv\Scripts\activate
# uvicorn main:app --reload
# http://127.0.0.1:8000/docs

'''
# Observação, o uso de:
    from fastapi.staticfiles import StaticFiles
    import os
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

independe e a execução:
    Fora da pasta: uvicorn SISTEMA-BANCARIO_05.main:app --reload
    Dentro da pasta: uvicorn main:app --reload
'''
