# ReproCheck — proof of concept for Smart Scholars problem 12

Date: 2026-12-02. AI-assisted development and testing by ChatGPT for @Xex33d; not yet an official contest submission. This is an independent implementation, not Anscombe's original code.

## Approach
Before accepting a paper, an editor records key numerical claims with explicit absolute tolerances and SHA-256 digests of the exact submitted analysis/data. In a separately isolated, no-network environment the editor reruns the approved analysis, captures JSON results and compares them to the frozen claims. The checker produces a machine-readable pass/fail report; missing/extra keys, incorrect numbers, nonfinite values, modified input bytes, duplicate JSON keys and empty manifests fail closed. A second execution can be compared to the first for determinism. No dependency downloads are needed for this example.

## Reproduction (Python 3.10+)
Run only the included, inspected example analysis; never execute arbitrary author code on an editor's workstation.

```sh
python analysis.py anscombe.csv > actual.json
python check.py manifest.json actual.json > report.json
python -m unittest -v
```
The expected values are the approximate published summary statistics of Anscombe's four datasets, with explicitly declared rounding tolerances. They are set independently of the resulting JSON. The four datasets have 11 points each; 24 scalar checks (six per dataset) cover sample counts, means, least-squares slopes/intercepts, and correlations. The data are the public numerical observations distributed with plotnine (https://plotnine.org/reference/anscombe_quartet.html), copied from the installed package. Reference: F. J. Anscombe, Graphs in Statistical Analysis (1973), DOI https://doi.org/10.1080/00031305.1973.10478966; summary statistics reference https://mathworld.wolfram.com/AnscombesQuartet.html. The analysis is newly written Python, not original author code.

## Limits
This is a small historical-data demonstration, not a test of a real editorial workflow or a validation across multiple papers. It does not verify qualitative conclusions, provenance of the data, honest analysis, scientific validity, or whether the analysis is hard-coded to pass. The verifier is not an execution sandbox and cannot safely run untrusted author scripts. Editors must freeze the manifest separately, retain logs, provision an isolated environment, inspect code and confirm claimed results are substantively meaningful. Numerical agreement alone cannot validate the central graphical argument in Anscombe's paper. The contest requires a working solution verified by judges, one entry per problem, AI disclosure, and potential live demonstration. No claim of meeting the full judging bar or winning is made. Funding and Philippine payout logistics have not been independently confirmed.

Official rules: https://smartscholars.in/open-problems.php
