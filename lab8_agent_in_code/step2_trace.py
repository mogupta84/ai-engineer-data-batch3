"""Lab 8, step 2: the same agent, now traced. Two traces, two places:
in the terminal, one line per tool call (a middleware: code that runs around every tool call), and in Azure,
every run, model call and tool call, sent to the Application Insights linked to the class Foundry project.

    python step2_trace.py --case 4         one case, traced
    python step2_trace.py --ask "..."      your own question, traced
"""
import asyncio
import time                                      # time each tool call

from agent_framework import Agent, function_middleware

from freshcart_tools import TOOLS
from lab8_common import make_client, ask, run_cases, options

# The agent's instructions: Lab 7's rules, word for word. Unchanged from step 1.
INSTRUCTIONS = """You are FreshCart's support agent. You help support staff decide refund requests.
Use read_refund_policy for every rule and quote its section number. Use get_customer_claims for every fact about a
customer or an order, on the day in the request; if there is no date, ask for it and decide nothing. Trust its numbers,
never the customer's own words.
Use get_official_number for business numbers. If the customer is a test account, say so and do not decide.
If the order belongs to a different customer, say so and share nothing about it.
End every decision with one line: DECISION: eligible, not eligible, or escalate to a supervisor, and why in a few words.
For more than one order, one DECISION line per order."""


# KEY PART 1. A middleware: code that runs around every tool call. @function_middleware marks it. Everything
# before call_next() runs before the tool; everything after runs once the tool has answered, and context.result
# holds that answer. Here it only prints both; the same place could also check a call, or stop it.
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


async def main():
    runs, only, question = options()
    client = make_client()
    # KEY PART 2. Tracing in Azure.
    # New in step 2: one line sends traces to the Application Insights linked to the Foundry project.
    # enable_sensitive_data=True also records the prompts and answers; fine for a class, not for real customers.
    await client.configure_azure_monitor(enable_sensitive_data=True)
    # KEY PART 3. The same agent as step 1, plus middleware=[trace_tool], so every tool call is printed.
    agent = Agent(client, INSTRUCTIONS, name="SupportAgent", tools=TOOLS, middleware=[trace_tool])
    # Plumbing: ask one question, or ask and score the 9 cases (both in lab8_common.py). No need to read it in class.
    if question:
        answer, calls, seconds = await ask(agent, question)
        print(answer, f"\n\ntools called: {calls}, {seconds}s")
    else:
        await run_cases(agent, runs, only)
    print("\nTraces sent to Azure; they show up there after 1 to 2 minutes.")

if __name__ == "__main__":                       # run only when started, not when another step imports it
    asyncio.run(main())
