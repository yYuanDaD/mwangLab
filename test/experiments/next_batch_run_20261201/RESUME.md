# Next-batch run (100 papers): paused, how to resume

Paused 2026-12-01 19:36 local by the owner ("再跑一篇就先停下来", then "停掉"). 65/100 recorded in
`runs_claude/progress.csv` (56 finished, 9 refused; 58 pass the decision-contract validator).
The three papers in flight were stopped; their folders are in `runs_claude/_interrupted/` and they
rerun from scratch.

## Setup (unchanged)

- Queue: `queue.csv` (100 rows, built by `make_queue.py` from the screen's reviewed lists in
  `E:\agent\mwangLab\test\experiments\paper_screen_20261124`), order `run_order.txt`.
- One headless Sonnet session per paper (`run_driver.py`, prompt `PROMPT.md` via `prompt_for.py`),
  code at 7a3c0e2 in this checkout; review only when a run is not finished+VALID.
- The driver deletes `_previous/` after each paper and its workers stop below 8 GB free disk.

## Resume

1. Delete the `STOP` file in this folder (while it exists, `prompt_for.py` prints nothing and
   drivers start no session).
2. Delete `run_order_b.txt` (it hid 23 rows from the first driver during the 8-way run; with it
   gone one driver takes every pending row).
3. From `E:\agent\mwangLab_pdf`:

```bash
PYTHONIOENCODING=utf-8 .venv-pdf/Scripts/python -u test/experiments/next_batch_run_20261201/run_driver.py --workers 4
```

For 8-way parallel, split the pending rows as on 2026-12-01: write the second half to
`run_order_b.txt` before starting the first driver, and start the second with
`DRIVER_B=1 RUN_ORDER=run_order_b.txt`.

After the batch: `cleanup_used.py` (dry run, then `--delete`) frees the inputs and intermediates of
finished papers.
