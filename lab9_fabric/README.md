# Lab 9: data pipelines in Microsoft Fabric that run without you

Handbook: Fabric_Lab9_pipeline.pdf. You work in your own Fabric workspace; your trainer gives you its name.

notebooks/lab9_2_enrich.ipynb    Part C: an AI label for every ticket, one model call per distinct text, with cost
notebooks/lab9_1_quality.ipynb   Part B in code, optional: the handbook builds Part B as a Dataflow by clicking;
                                 this notebook does the same checks in Python. Use one or the other, not both.
Part E is a Fabric data agent, built in the browser; data_agent_instructions.txt holds its instructions. Its optional code,
code/lab9_3_ask_the_lake.py, has its own Python environment and .env file. Open the code folder in VS Code and set it up once:

1. Make its Python environment as in Lab 8 step 0: Python: Create Environment, Venv, tick requirements.txt.
   Then open a New Terminal, so it uses this folder's .venv.
2. Make a new file named .env in the code folder with two lines, each NAME=value: FOUNDRY_PROJECT_ENDPOINT (copy it from Lab 8's .env)
   and LAKE_SQL_ENDPOINT, your lakehouse's SQL address (the handbook's Part E says where to copy it).
3. Sign in as in Lab 8: VS Code's Sign in to Azure, or az login.

lab8_common.py, cases.py and freshcart_tools.py are copies of Lab 8's files.

Import a notebook in your workspace with Import, Notebook, From this computer, then attach your lakehouse
freshcart_lake in each one (Explorer, Add data items).
