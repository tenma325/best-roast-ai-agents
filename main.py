"""Best One-Line Roast of AI Agents - the standup that ate the task.

Written for the make.fun bounty 'Best One-Line Roast of AI
Agents Wins' (hamsyh): one line, at most 160 characters, that
roasts overhyped AI agents, aimed at the hype itself, kept to
a single sentence with no setup that needs a second line.

The angle here is not the usual chatbot joke. The agent in
this line does not hallucinate or apologise; it fundraises.
It raises two million dollars to automate a single to-do
list, then spends that promise the way startups do: hiring
three sub-agents, scheduling a standup, and booking a retro,
all to agree, ceremonially, to start tomorrow instead.

That is the roast: autonomy sold as revolution, delivered
as project management. The bigger the org chart grows, the
smaller the actual work becomes, until procrastination is
the only deliverable that ships exactly on schedule.
"""

from pathlib import Path

ENTRY = (
    "My agent raised $2M to automate my to-do list, then hired "
    "three sub-agents, a standup, and a retro to decide to start tomorrow."
)


def roast_stays_on_the_hype(line: str) -> bool:
    """The roast must target agent hype, not a generic chatbot gag.

    Fundraising, sub-agents, a standup and a retro are the
    specific machinery of overhyped autonomy, so a line that
    loses any of them loses the fresh angle the brief asks
    for and slides back into recycled chatbot jokes.
    """
    return (
        1 <= len(line) <= 160
        and "\n" not in line
        and line.endswith(".")
        and "sub-agents" in line
        and "standup" in line
        and "retro" in line
    )


def tomorrow_is_the_only_deadline() -> str:
    """Why tomorrow, specifically, is the punchline of this roast.

    A weak roast would say the agent never works at all, which
    is easy to dismiss as exaggeration. Tomorrow is sharper:
    the agent fully intends to work, has meetings proving it,
    and will hold the same meeting again the day after that.
    """
    return "autonomy, rescheduled daily by unanimous standup vote"


def main() -> None:
    assert roast_stays_on_the_hype(ENTRY), "the roast must stay on the hype"
    assert tomorrow_is_the_only_deadline().startswith("autonomy")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
