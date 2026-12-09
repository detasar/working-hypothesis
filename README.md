# Working Hypothesis

Working Hypothesis is an agent skill for investigating a research problem. Give it a puzzling result, a tentative explanation, or a paragraph whose main claim you doubt. The agent takes responsibility for finding out what that claim is worth. It develops a competing explanation, reads the evidence, performs the checks it can, and uses the result to decide what to investigate next.

Consider a university that introduces weekly reminders and sees on-time submissions rise from 72% to 80%. A reviewer might ask whether students also received more time. An investigator opens the deadline policy, finds the extra 48 hours, and reruns the comparison. In the fictional records included here, the share submitting by the original deadline **fell from 72% to 68%**. That changes both the finding the paper can report and the study needed to learn whether reminders helped.

## Try it

Attach your draft, sources or data and give the agent a question it can pursue. A finished manuscript is optional.

> I think X explains Y. Here are my reasons and the records I used. Investigate the strongest competing explanation. Run the checks you can, revise the claim in light of the results, then investigate the revised claim. Show me what changed your mind and what remains open.

To try the included case, ask the agent to use the four records and the CSV in the deadline example. You can reproduce its arithmetic directly with Python 3 and the standard library.

```sh
python3 examples/deadlines/recalculate.py
```

| Definition applied to the submissions | Before reminders | During the pilot | Change |
| --- | ---: | ---: | ---: |
| Official definition used in each term | 72% | 80% | +8 percentage points |
| Original deadline in both terms | 72% | 68% | −4 percentage points |
| Original deadline plus 48 hours in both terms | 82% | 80% | −2 percentage points |

The first revision came from reading how the registrar classified submissions. The second came from counting them again. The rollout record then set a limit on the inference. Every section introduced reminders and the grace period together. Recounting can establish how many submissions arrived by each cutoff. Isolating the effect of reminders requires an independent comparison under the same deadline policy. [Case and records](examples/deadlines/case.md) · [Synthetic counts](examples/deadlines/submissions.csv) · [Calculation](examples/deadlines/recalculate.py)

## What the agent does in each round

| Question | Work it triggers |
| --- | --- |
| Where could this reasoning fail? | Reconstruct the best case for the claim. Identify up to three consequential weak links. Choose the one for which a check could most change the answer. |
| What did the cited research actually establish? | Open the pivotal papers or supplied records. Locate the relevant passage, method, table, or figure. Check whether the draft changed the population, outcome, comparison, or strength of the finding. |
| What assumption turns this evidence into this conclusion? | Vary a definition, challenge a measurement, or work through a rival interpretation. Identify what evidence could distinguish the accounts, or which value judgment would have to be defended. |

The agent then makes a research decision. It can run a new analysis, seek a missing result, preserve a claim that survived criticism, or abandon an explanation it originally favored. The revised account becomes the subject of the next round. A human can work alongside it, but the agent can carry both investigation and revision across rounds on its own.

## Why iterate?

A weak objection can make a good paper worse. Suppose a critic demanded a control group before allowing the author to report the two observed submission rates. The investigator should reject that objection. Counting submissions answers a descriptive question. Explaining what caused the difference requires a different comparison. Deciding which criticism deserves action is itself part of doing research.

Two ideas from the philosophy of science inform the method. One is to look for a result on which competing explanations make different predictions. The other is to recognize when the evidence still fits more than one explanation. Together they give the agent a reason to continue and a reason to stop. [John R. Platt, *Strong Inference*](https://doi.org/10.1126/science.146.3642.347) · [*Underdetermination of Scientific Theory*, Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/scientific-underdetermination/)

For academic writing, ask for the defensible finding, the changes in reasoning that led to it, and the specific evidence that could change it again. You can also request a revised paragraph. The review trace lets the author distinguish their starting claim, the agent's contribution, and the checks they can reproduce.

## Use the skill

The repository root is the skill folder. Copy it, with the name `working-hypothesis`, into the appropriate location in your writing project. Then start a session in that project.

| Environment | Location | Invocation |
| --- | --- | --- |
| Codex | `.agents/skills/working-hypothesis/` | `$working-hypothesis` |
| Claude Code | `.claude/skills/working-hypothesis/` | `/working-hypothesis` |

In a chat without skill installation, supply the instructions together with your research materials. Numerical checks require an environment that can execute them. [Full skill instructions](SKILL.md)
