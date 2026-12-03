"""Lab 8, step 4: the same agent, with a tool you write. compare_months answers "how did X change from one month
to another" with official numbers, so the model never does the sum itself.

    python step4_tool.py --ask "How did the refund rate change from February to March 2024?"
    python step4_tool.py                   the 9 cases, to check the new tool broke nothing
    python step4_tool.py --chat            chat, with memory, as in step 3
"""
import asyncio
import logging                                   # show the memory library's warnings
import os                                        # read the project address
import re                                         # make your account name a valid memory scope
import sys                                       # read --chat
import time                                      # time each tool call
from typing import Annotated                     # describe each parameter for the model

from agent_framework import Agent, function_middleware
from agent_framework.foundry import FoundryMemoryProvider    # long-term memory, kept in a Foundry memory store

from freshcart_tools import TOOLS, get_official_number
from lab8_common import make_client, ask, run_cases, options, who_am_i, async_sign_in, TIME_LIMIT

# KEY PART 1. The instructions: Lab 7's rules, plus one line for the new tool (the last one). That line tells the
# model when to use compare_months; without it, the model may still do the sum itself.
INSTRUCTIONS = """You are FreshCart's support agent. You help support staff decide refund requests.
Use read_refund_policy for every rule and quote its section number. Use get_customer_claims for every fact about a
customer or an order, on the day in the request; if there is no date, ask for it and decide nothing. Trust its numbers,
never the customer's own words.
Use get_official_number for business numbers. If the customer is a test account, say so and do not decide.
If the order belongs to a different customer, say so and share nothing about it.
End every decision with one line: DECISION: eligible, not eligible, or escalate to a supervisor, and why in a few words.
For more than one order, one DECISION line per order.
Use compare_months to compare a business number between two months; never work out a change yourself."""
# New in step 4: the last line above.


# KEY PART 2. Your own tool. Annotated[str, "..."] gives each parameter a note the model reads, and the docstring
# says what the tool does. The function asks get_official_number for both months and does the sum in code, so the
# answer is the same every time and the model never does arithmetic itself.
# New in step 4: your own tool. An ordinary function; its name, docstring and parameter notes are all the model sees.
def compare_months(
        metric: Annotated[str, "revenue, order_count or refund_rate"],
        first_month: Annotated[str, "The earlier month, YYYY-MM, within 2024"],
        second_month: Annotated[str, "The later month, YYYY-MM, within 2024"]) -> dict:
    """Compare one official FreshCart number between two months of 2024: both values, the change, and the
    change in percent of the first month."""
    a, b = get_official_number(metric, first_month), get_official_number(metric, second_month)
    if not (a.get("ok") and b.get("ok")):
        return {"ok": False, "message": a.get("message") or b.get("message")}
    change = b["value"] - a["value"]
    percent = round(change / a["value"] * 100, 1) if a["value"] else None
    return {"ok": True, "metric": metric, "first_month": first_month, "first_value": a["value"],
            "second_month": second_month, "second_value": b["value"],
            "change": round(change, 4), "change_percent": percent}


# From step 2, unchanged: the trace middleware. No need to explain it again.
@function_middleware
async def trace_tool(context, call_next):
    """New in step 2: runs around every tool call the agent makes. Prints what it asked for and what came back."""
    start = time.time()
    print(f"    tool {context.function.name}, asked with {dict(context.arguments)}")
    await call_next()                                            # the tool itself runs here
    result = context.result                                      # the tool's answer, as the agent will read it
    text = " ".join(str(getattr(part, "text", part)) for part in result) if isinstance(result, list) else str(result)
    text = " ".join(text.split())                               # one line: no line breaks or runs of spaces
    print(f"    tool {context.function.name}, answered in {time.time() - start:.1f}s: {text[:150]}")


# From step 3, unchanged: the memory store's name and the chat loop. No need to explain them again.
MEMORY_STORE = "lab8-memory"                     # the class memory store, made once by the trainer


async def chat(agent, you):
    """New in step 3: a conversation. One session per chat; the memory store outlives every chat."""
    session = agent.create_session()             # short-term memory: everything said in this chat
    print(f"Chatting as {you}. Type new for a new chat, bye to stop.")
    while True:
        try:
            text = input("\nyou: ").strip()
        except (EOFError, KeyboardInterrupt):    # Ctrl+C or the end of the input: stop quietly
            break
        if text.lower() == "bye":
            break
        if text.lower() == "new":
            session = agent.create_session()     # a new chat: the session forgets, the memory store does not
            print("(new chat)")
            continue
        try:
            response = await asyncio.wait_for(agent.run(text, session=session), TIME_LIMIT)
        except asyncio.TimeoutError:
            print(f"agent: (no answer: gave up after {TIME_LIMIT} seconds)")
            continue
        print(f"agent: {response.text}")


async def main():
    runs, only, question = options()
    client = make_client()
    # From step 2, unchanged.
    # New in step 2: one line sends traces to the Application Insights linked to the Foundry project.
    # enable_sensitive_data=True also records the prompts and answers; fine for a class, not for real customers.
    await client.configure_azure_monitor(enable_sensitive_data=True)
    if "--chat" in sys.argv:
        # From step 3, unchanged: connect long-term memory (see step3_memory.py for the explanation).
        # New in step 3: long-term memory. It reads what it knows about you before each answer, and saves what it
        # learnt after it (update_delay=0: at once, not after 5 minutes of quiet).
        you = who_am_i()                         # your class account, so your memories stay yours
        scope = re.sub(r"[^A-Za-z0-9_-]", "_", you)   # a scope allows only letters, digits, - and _: no @ or dots
        logging.getLogger("agent_framework_foundry").addHandler(logging.StreamHandler())   # show memory errors here
        async with async_sign_in() as credential, FoundryMemoryProvider(
                project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential,
                memory_store_name=MEMORY_STORE, scope=scope, update_delay=0) as memory:
            try:                                 # a missing store fails quietly later, so check it now
                await memory.project_client.beta.memory_stores.get(MEMORY_STORE)
            except Exception as error:
                raise SystemExit(f"Cannot open the memory store {MEMORY_STORE}; tell your trainer. ({error})")
            agent = Agent(client, INSTRUCTIONS, name="SupportAgent", tools=TOOLS + [compare_months], middleware=[trace_tool],
                          context_providers=[memory])
            await chat(agent, you)
        return
    # KEY PART 3. Give the agent the new tool.
    # New in step 4: tools=TOOLS + [compare_months], here and in the chat above.
    agent = Agent(client, INSTRUCTIONS, name="SupportAgent", tools=TOOLS + [compare_months], middleware=[trace_tool])   # no memory
    # Plumbing: ask one question, or ask and score the 9 cases (both in lab8_common.py). No need to read it in class.
    if question:
        answer, calls, seconds = await ask(agent, question)
        print(answer, f"\n\ntools called: {calls}, {seconds}s")
    else:
        await run_cases(agent, runs, only)
    print("\nTraces sent to Azure; they show up there after 1 to 2 minutes.")

if __name__ == "__main__":                       # run only when started, not when another step imports it
    asyncio.run(main())
