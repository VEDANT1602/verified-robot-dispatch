# Two stations drawing from one ten-ticket batch

This is a teaching example with two stations and a finite, shuffled order batch. Sending each station for a different product scored 0.475 under a common shuffled batch, against 0.175 for two empty dock visits. With separate queues, that same fetch plan fell to 0.155. The choice depends on how orders reach the stations.

| Plan chosen before tickets arrive | Worst expected utility, separate queues | Worst expected utility, shared batch |
| --- | ---: | ---: |
| Both visit the dock empty | 0.175 | 0.175 |
| Only one fetches | 0.165 | 0.165 |
| One fetches A, the other B | 0.155 | 0.475 |

The batch can contain one to nine A tickets. Enumerating its 90 ordered draws for each mix gives the shared-batch scores. With five A and five B, the chance both deliveries are correct is (5/10) × (5/9) = 5/18. That probability answers a different question from the average utility, which includes travel cost and dock credit. These payoffs describe a constructed teaching example. [Exact fractions](study/ticket_scores.csv) · [Utility assumptions](study/README.md)

From the root, `python study/dispatch_note.py --check` enumerates the assignments and compares them with the saved scores without writing to disk. The root program is the earlier robot-route simulation.

Teaching note by Vedant Thaker. [Edition history](study/PREPARATION.md) · [Technical-report catalog](https://github.com/VEDANT1602/research-library/blob/main/CATALOG.md)

[Paper (PDF)](manuscript.pdf) · [Editable text](manuscript.md) · [Methods and study files](study/README.md) · [Manuscript history](study/VERSION.md)

[Author-owned software license](LICENSE) · [Third-party terms](LICENSING.md) · [Previous version](https://github.com/VEDANT1602/verified-robot-dispatch/tree/a5d261c7234efdbae95609d4905871666e3f09ad)
