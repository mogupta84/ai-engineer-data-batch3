# Lab 11: privacy and access control, who may see what

Start with the handbook, **[Lab11_who_may_see_what.pdf](Lab11_who_may_see_what.pdf)**. Everything runs in the
browser.

```
Lab11_who_may_see_what.pdf   the handbook
lab11_support_notes.txt      G1: the support notes to paste in (made up for the lab); open it and copy all its text
lab11_g2_queries.txt         G2: three ready-made searches to paste into Search explorer
code/                        the optional Lab 11 scripts, with their own Python environment and .env file
```

To run the optional code, open the code folder in VS Code and set it up once. No copy of this repository yet?
In VS Code: Ctrl+Shift+P, Git: Clone, paste https://github.com/mogupta84/ai-engineer-data-batch3 (if VS Code offers
to download Git, tell your trainer). Install the Python and Azure Resources extensions if they are missing.
Answer Yes, I trust the authors when you open the folder.

1. Make its Python environment once, about 2 to 3 minutes: Ctrl+Shift+P, Python: Create Environment, Venv,
   Python 3.10 or newer, tick requirements.txt, OK.
   Then open a New Terminal, so it uses this folder's .venv.
2. Make a new file named .env in the code folder with four lines, each NAME=value: FOUNDRY_PROJECT_ENDPOINT=https://itc-ai-trainer-0359-resource.services.ai.azure.com/api/projects/itc-ai-trainer-0359,
   SEARCH_ENDPOINT=https://freshcart-search-b3b.search.windows.net (the service that holds the Lab 11 index, for every
   account), SEARCH_QUERY_KEY (a query key of freshcart-search-b3b, from your trainer), and
   LANGUAGE_ENDPOINT=https://itc-ai-trainer-0359-resource.cognitiveservices.azure.com/ (the class AI resource).
3. Sign in with your class account: on the Windows class VM, the Azure icon on VS Code's left bar, Sign in to Azure;
   on any other computer, az login in the terminal.

lab8_common.py and cases.py are copies of Lab 8's files. The trainer's index script, code/lab11_0_build_index.py,
also needs SEARCH_ADMIN_KEY of freshcart-search-b3b in that .env, and the out/read folder that lab2_ingest_index/trainer_build_shared_index.py
writes on Day 2.
