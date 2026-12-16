# Batch Return Check

**Find malformed requests before a batch upload.** Check one JSONL manifest for duplicate IDs, ambiguous JSON fields, mixed models and mismatched endpoints.

[Try the free browser checker](https://developer-release-checks.peakedart9.chatgpt.site/batch-return/) · [Run the CLI](#run-locally) · [Use the GitHub Action](#github-action)

[![Featured in Awesome-Tools](https://img.shields.io/badge/Featured_in-Awesome--Tools-17654b)](https://github.com/YSGStudyHards/Awesome-Tools) <!-- accepted-list:YSGStudyHards/Awesome-Tools -->
[![License: MIT](https://img.shields.io/badge/license-MIT-12654c.svg)](https://github.com/vova12345678910/batch-return-check/blob/main/LICENSE)
[![Verify](https://github.com/vova12345678910/batch-return-check/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/vova12345678910/batch-return-check/actions/workflows/verify.yml)

## Run locally

The CLI and Action are free under MIT. Use Python 3.9+ with no additional packages. The example deliberately exits 1. Your files stay on the machine running the check.

```bash
git clone --depth 1 https://github.com/vova12345678910/batch-return-check.git
cd batch-return-check
python3 check.py examples/requests.jsonl
```

```text
line 2: mixed models. Split requests by model.
```

Line 2 selects another model. Split the requests by model or change example-b to example-a to pass this structural check.

## Input and limits

Use one JSON object per line. Each request needs a unique nonblank string `custom_id`, method `POST`, a `/v1/` path and an object `body`. The checker compares model names when supplied. Example model names are placeholders. Endpoint-specific payload validation and model availability are outside this check.

## GitHub Action

Replace the failing example paths with your own checked-in files. This example follows main. Pin a reviewed commit SHA for reproducible runs.

```yaml
name: Batch Return Check
on: [pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: vova12345678910/batch-return-check@main
        with:
          manifest: examples/requests.jsonl
```

Exit 0 means the check passed. Exit 1 flags a finding. Exit 2 indicates an input or configuration error, except that malformed JSONL requests are findings. Run the regression tests with `python3 -m unittest discover -s tests -v`.

## Optional Studio edition

Match the request manifest to output and error files. Separate completions, missing results and retry candidates before sending another batch. [View a sample report](https://developer-release-checks.peakedart9.chatgpt.site/samples/batch-example.html).

<!-- studio-checkout -->
[**Batch Return Ledger Studio · $19 one-time download · USDT BEP20**](https://developer-qa-checkout-counts.peakedart9.chatgpt.site/buy/batch-return)
<!-- /studio-checkout -->
