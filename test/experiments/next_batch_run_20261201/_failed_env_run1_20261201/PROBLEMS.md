
## PMID36830344 (GSE220191)

- Every python.exe call from the .venv-pdf path was rejected as "multiple operations" needing approval, so inspect and execute never ran. Details: `PMID36830344/HANDBACK.md`.

## PMID34333829 (GSE164873)

- Every python invocation was blocked by the permission layer ("requires approval"), so the inspect step never ran; no HANDBACK.md was written Details: `PMID34333829/HANDBACK.md`.

## PMID42623301 (GSE344191)

- every python call to case_runner inspect was blocked as needing approval ("multiple operations"); data/GSE344191 not cached Details: `PMID42623301/HANDBACK.md`.

## PMID42450348 (GSE299436)

- every python.exe call blocked at the permission prompt (needs approval, none given), so case_runner inspect/execute never ran Details: `PMID42450348/HANDBACK.md`.

## PMID42722330 (GSE319401)

- every Python call (case_runner inspect/execute) was denied by session permissions; GSE319401 not cached in data/, so no inspect, download or execution Details: `PMID42722330/HANDBACK.md`.

## PMID40122927 (GSE309457)

- environment blocked every run of .venv-pdf\Scripts\python.exe (even --version) and $env: assignment, so case_runner inspect/execute never ran Details: `PMID40122927/HANDBACK.md`.

## PMID43060636 (GSE287100)

- every Python command (.venv-pdf python.exe, even --version) and setting PYTHONIOENCODING needed approval that was never granted; GSE287100 not cached Details: `PMID43060636/HANDBACK.md`.

## PMID39935788 (GSE270280)

- session permissions refused every call to .venv-pdf\Scripts\python.exe (even --version), so case_runner inspect could not run; GSE270280 not cached in data/ Details: `PMID39935788/HANDBACK.md`.

## PMID37922340 (GSE220181)

- harness permissions refused every Python call (even python --version) and New-Item; repository tools never ran, so no tool problem is known Details: `PMID37922340/HANDBACK.md`.

## PMID39081972 (GSE203554)

- .venv-pdf python calls blocked pending approval (even --version); setting $env:PYTHONIOENCODING blocked; GSE203554 not cached in data/ Details: `PMID39081972/HANDBACK.md`.

## PMID42982205 (GSE343656)

- The permission layer needed approval for every run of .venv-pdf\Scripts\python.exe, even --version, and refused setting PYTHONIOENCODING, so case_runner inspect never ran Details: `PMID42982205/HANDBACK.md`.

## PMID40267910 (GSE186251)

- harness permission layer refused every .venv-pdf python.exe call (even --version) and $env: setting; WebFetch not granted; GSE186251 not cached Details: `PMID40267910/HANDBACK.md`.

## PMID30782076 (GSE115156)

- environment only: all python.exe calls and web fetches need approval and were blocked; no repo tool reached Details: `PMID30782076/HANDBACK.md`.
