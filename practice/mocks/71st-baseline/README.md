# Baseline mock: BPSC 71st Prelims (W0)

A true baseline: sit it **before** reading the study docs, and don't look anything up.

## Sitting it
1. Paper: [71st Prelims GS booklet](../../../papers/prelims/71st-prelims-GS.pdf) (Series E, 150 questions, English and Hindi on facing pages). Print it, or open it on a second screen. The answers are not in it.
2. **2 hours**, one sitting, timer on, phone away.
3. Marking, as on the real paper: **+1 right, −⅓ wrong**. Mark **E** when you choose not to attempt (0 marks), as the new option-E rule expects. Guess only if you can rule out at least one option.
4. Write your answers on paper first, the way you would on an OMR sheet.

## Scoring it
1. Copy your answers into [answers.txt](answers.txt): one per line, e.g. `17 B`. Leave a line blank or write `E` for not attempted.
2. Run:

   ```bash
   python3 tools/score_mock.py 71 practice/mocks/71st-baseline/answers.txt
   ```

3. It writes `result.md` here: your score, marks by subject, and every question you got wrong. Or just send me your answers and I'll score it.

Five questions were deleted in BPSC's final key, so the score is out of 145. The 71st UR cut-off was **88**.
