# Did reminders make students submit earlier?

This is a fictional investigation. The records below and the submission counts were created for this example. The calculations can be reproduced.

## The records available to the investigator

| Record | Contents |
| --- | --- |
| A · Pilot dashboard, term comparison | The share of assignments marked on time rose from 72% in the preceding term to 80% in the pilot. |
| B · Registry memo, deadline rule | In the preceding term the registrar counted submissions through the original deadline as on time. In the pilot the registrar counted submissions through 48 hours after that deadline. |
| C · Rollout log, participating sections | All sections introduced weekly reminders and the new grace period on the same date. No section received just one of the two changes. |
| D · Timestamp extract | The CSV counts every assignment due in the participating sections, 100 per term. Every assignment was eventually submitted. Each submission falls in exactly one bin, measured against its original deadline. The extract contains no student-level covariates. |

## An investigation in two revisions

**Starting hypothesis.** Weekly reminders helped students submit earlier. Record A makes this plausible. An observation that would count in its favor is an increase in the share arriving by the same cutoff in both terms.

**First revision.** The investigator checks how the dashboard defined its outcome. Record B shows that the pilot gave submissions an extra 48 hours to count as on time. The eight-point increase describes compliance with each term’s rule. Whether submissions arrived earlier is now an open empirical question. Record D contains the observations needed to test it.

**Second revision.** The investigator reruns the comparison using a common cutoff. By the original deadline the share falls from 72% to 68%. Using a common 48-hour allowance it also falls, from 82% to 80%. The 12 pilot submissions inside the grace period explain the arithmetic of the headline. Adding those twelve points to the four-point decline by the original cutoff yields the reported eight-point increase. How students would have behaved under a different policy remains unknown.

**What survives.** At both observed cutoffs a smaller share had submitted in the pilot. The three time bins leave the exact mean submission time undetermined. Reminders could still have accelerated some submissions while the grace period encouraged others to wait. Record C supplies no independent contrast that could distinguish those effects, and the two terms could also differ in other ways.

**Stopping point.** More calculations on these bins cannot isolate the effect of reminders. To reopen the causal question, obtain a contemporaneous comparison with the same grace rule and different, credibly assigned reminder exposure. A randomized reminder rollout under a fixed deadline would provide one.

## Reproduce the calculation

From the repository root, run the following command. The script uses Python’s standard library.

```sh
python3 examples/deadlines/recalculate.py
```

| Counting rule | Before | Pilot | Change |
| --- | ---: | ---: | ---: |
| Official rule in each term | 72% | 80% | +8 percentage points |
| Original deadline for both | 72% | 68% | −4 percentage points |
| Original deadline plus 48 hours for both | 82% | 80% | −2 percentage points |
