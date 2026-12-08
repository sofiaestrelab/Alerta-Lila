Como Executar Localmente
========================

**Pré-requisitos:** Python 3.10 ou superior, pip e um navegador atualizado. O acesso à API Gemini é opcional e exige internet e chave própria.

Instalação e Execução
---------------------

.. code-block:: powershell
   :caption: Windows (PowerShell)

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   python app/app.py

.. code-block:: bash
   :caption: Linux ou macOS

   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python app/app.py

Acesse http://localhost:5001 no navegador.

.. warning::

   Não abra o HTML diretamente: a interface depende do servidor Flask.

Configuração Opcional da IA
---------------------------

Defina as variáveis **antes** de iniciar o servidor:

.. code-block:: powershell
   :caption: Windows (PowerShell)

   $env:GEMINI_API_KEY = "SUA_CHAVE_GEMINI"
   $env:AMPARA_SECRET_KEY = "SUA_CHAVE_SECRETA_FORTE"

.. code-block:: bash
   :caption: Linux ou macOS

   export GEMINI_API_KEY="SUA_CHAVE_GEMINI"
   export AMPARA_SECRET_KEY="SUA_CHAVE_SECRETA_FORTE"

Repositório
-----------

O código do protótipo está em `beatrizamc/hackathon-hexamind <https://github.com/beatrizamc/hackathon-hexamind>`_.
