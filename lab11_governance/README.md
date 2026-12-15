# Lab 11: privacy and access control, who may see what

Start with the handbook, **[Lab11_who_may_see_what.pdf](Lab11_who_may_see_what.pdf)**. Everything runs in the
browser.

```
Lab11_who_may_see_what.pdf   the handbook
lab11_support_notes.txt      G1: the support notes to paste in (made up for the lab); open it and copy all its text
lab11_g2_queries.txt         G2: three ready-made searches to paste into Search explorer
code/                        the optional Lab 11 scripts, with their own Python environment and .env file
```

To run the optional code, open the code folder in VS Code and set it up once:

1. Make its Python environment as in Lab 8 step 0: Python: Create Environment, Venv, tick requirements.txt.
   Then open a New Terminal, so it uses this folder's .venv.
2. Make a new file named .env in the code folder with four lines, each NAME=value: FOUNDRY_PROJECT_ENDPOINT (copy it from Lab 8's .env),
   SEARCH_ENDPOINT=https://freshcart-search-b3b.search.windows.net (the service that holds the Lab 11 index, for every
   account), SEARCH_QUERY_KEY (a query key of freshcart-search-b3b, from your trainer), and
   LANGUAGE_ENDPOINT (the class AI resource address, the same as FOUNDRY in Lab 10's notebooks; your
   trainer gives it to you).
3. Sign in as in Lab 8: VS Code's Sign in to Azure, or az login.

lab8_common.py and cases.py are copies of Lab 8's files. The trainer's index script, code/lab11_0_build_index.py,
also needs SEARCH_ADMIN_KEY of freshcart-search-b3b in that .env, and the out/read folder that lab2_ingest_index/trainer_build_shared_index.py
writes on Day 2.
