# Capstone: an Enterprise Data Agent you can prove works (Day 12)

Teams of 4, set by the trainer, all on the same problem: a refunds and support desk assistant for FreshCart.
Discussed in class, then built and handed in offline. At the end of Day 12 each team shows its work so far in a live demo: 10 minutes plus 5 of questions, no slides, no marks. N is your team number.
The files below are in the order you use them. Capstone_README.pdf is this page as a PDF.

```
Capstone_brief.pdf          Read it first, as a team: the seven parts, the marking, what to build and where
                            the steps are (pages 3 and 4), the results sheet and the 13 test questions (page 5),
                            and the teams (page 6).
Part1_pipeline_steps.pdf    Part 1 step by step: the capstone names, the order of the pipeline steps, and what
                            to skip in the Lab 9 and Lab 10 handbooks.
Done_looks_like_this.pdf    The numbers a correct build shows, and what to do when a screen surprises you.
notebooks/                  capstone_enrich, capstone_refresh, capstone_health (part 1). Import them into
                            Capstone team N and attach only capstone_lake. In capstone_enrich, paste the model
                            address https://itc-ai-trainer-0359-resource.cognitiveservices.azure.com/ into FOUNDRY.
agent_instructions.txt      Parts 3 to 5: paste into the agent's Instructions. It covers both tools, freshcart_lab7
                            and freshcart_sql (NL2SQL, Lab 6's schema, rules and examples).
eval/                       Part 6 evaluation: capstone_eval_cases.jsonl (the 13 test questions with their right
                            answers, the dataset) and right_answer_prompt.txt (the judge's instructions).
reindex_later/              refund_policy_update_2025.pdf (part 2): the new file for the re-index step. Upload
                            it only after the first index is built, then ask: "What do customers get for
                            choosing wallet credit from 2025?"
sample_support_notes.txt    Part 7: made-up notes with made-up personal data.
hand_in/                    Copy this folder, fill it and hand it in: results_and_tests.xlsx (results sheet and
                            the 13 test questions), runbook_entry.docx (the alert rule), written_answers.docx,
                            screenshots/ (one folder per part), and work_log.docx if you keep one (optional).
```

Also in this repository, not copied here:

- **The 7 FreshCart files** for part 2 are in [`../data/raw`](../data/raw). Upload those 7 only.
- **The claims tool** for part 5 is [`../lab7_enterprise_agent/openapi_lab7.json`](../lab7_enterprise_agent/openapi_lab7.json).
  Replace YOUR-APP-ADDRESS with freshcart-lab7.azurewebsites.net, as in Lab 7 Part B.
- **The class handbooks**, for the screens: Day 2 in [`../lab2_ingest_index`](../lab2_ingest_index) (container,
  knowledge base, counting the index), Day 3 in [`../lab3_rag_rerank`](../lab3_rag_rerank) (an agent with Foundry IQ
  knowledge), Lab 7 in [`../lab7_enterprise_agent`](../lab7_enterprise_agent) (the OpenAPI tool), Lab 9 in
  [`../lab9_fabric`](../lab9_fabric), Lab 10 in [`../lab10_monitoring`](../lab10_monitoring) and Lab 11 in
  [`../lab11_governance`](../lab11_governance). Import the notebooks in `notebooks/` here, not the lab ones: these
  are already named for the capstone. In Lab 9, skip Part E (data agents): the capstone has no data agent. In Lab 11,
  G1 (personal data) and G2 (who sees which documents) are needed; skip G3.

The two addresses, also on page 2 of the brief: the model address
https://itc-ai-trainer-0359-resource.cognitiveservices.azure.com/ for capstone_enrich, and the claims tool address
freshcart-lab7.azurewebsites.net for openapi_lab7.json. Neither works without your own sign-in or the key
already in the Foundry connection. Keep keys out of everything you commit or hand in.
