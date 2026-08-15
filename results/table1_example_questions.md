# Table 1. Example benchmark questions

Five representative questions from the 30-question benchmark.

| Question ID | Question type | Question | Correct answer | Supporting event IDs |
|---|---|---|---|---|
| Q03 | Active blocker | What is the only active blocker at the end of Day 30? | Keyboard-only smoke coverage is incomplete. | E086 |
| Q16 | Multi-event reasoning | Which tasks changed owners more than once by Day 30? | Privacy-safe learning analytics and legacy accessibility cleanup changed owners multiple times. | E055; E090 |
| Q17 | Multi-event reasoning | Which blocker was active earlier, resolved, and followed by a later related active blocker? | Browser dependency installation was resolved, then keyboard-only smoke coverage became the later active blocker. | E017; E086 |
| Q25 | Canceled information | Which canceled features should not be included in the current MVP? | Standalone terminal demo mode, Live Help offline fallback, and the guided paths desktop mockup should not be included. | E035; E045; E059 |
| Q27 | Outdated information | Which older release deadline would be wrong if the AI relied only on early notes? | July 13 is outdated; the current MVP release target is July 17, 2026. | E085 |

Source: `data/evaluation_questions.csv`.
