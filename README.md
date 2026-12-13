# Batch Return Check

<!-- studio-checkout -->
[![Buy Studio Edition ($39) — Instant Download](https://img.shields.io/badge/Buy%20Studio%20Edition%20%C2%B7%20%2439-Instant%20Download-086149?style=for-the-badge)](https://app.lava.top/products/ba0be869-d50e-4cc5-a21f-a187ae6cd60f)

**Batch Return Ledger** · Before you pay for a retry, match request IDs to results and errors to avoid repeating completed work. [Try the free browser checker](https://developer-release-checks.peakedart9.chatgpt.site/batch-return/)
<!-- /studio-checkout -->

[![Featured in Awesome-Tools](https://img.shields.io/badge/Featured_in-Awesome--Tools-17654b)](https://github.com/YSGStudyHards/Awesome-Tools) <!-- accepted-list:YSGStudyHards/Awesome-Tools -->

[![License: MIT](https://img.shields.io/badge/license-MIT-12654c.svg)](https://github.com/vova12345678910/batch-return-check/blob/main/LICENSE)
Free checker and CLI under MIT. Paid downloads are licensed separately.

Catch duplicate custom IDs before a batch upload. The free Action checks one JSONL request manifest offline.


**Paid edition** — Match results and errors to requests and export retry candidates without resending completed work.

```text
Before  [exit 1]  line 2: duplicate custom_id 'a'
After   [exit 0]  2 request IDs checked
```

Change the second custom ID from a to b.

**Median 31.83 ms · p95 35.72 ms** · First output line shown for each run. 40 local processes on macOS ARM64, Python 3.11.0, corrected fixture, one warm-up. Includes process startup. Nearest-rank p95 is the 38th sorted duration. These timings describe this small check only.

[![Verify](https://github.com/vova12345678910/batch-return-check/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/vova12345678910/batch-return-check/actions/workflows/verify.yml)

## Reproduce the result

Run in a fresh clone using Bash. The example creates or replaces the named fixture files. The first check intentionally exits 1.

```bash
printf '%s' '{"custom_id":"a","method":"POST","url":"/v1/responses","body":{"model":"fixture","input":"Hello"}}
{"custom_id":"a","method":"POST","url":"/v1/responses","body":{"model":"fixture","input":"Hello"}}
' > requests.jsonl
python3 check.py requests.jsonl
printf '%s' '{"custom_id":"a","method":"POST","url":"/v1/responses","body":{"model":"fixture","input":"Hello"}}
{"custom_id":"b","method":"POST","url":"/v1/responses","body":{"model":"fixture","input":"Hello"}}
' > requests.jsonl
python3 check.py requests.jsonl
```

## Run the free check in CI

Save as `.github/workflows/release-check.yml`. Commit your input files or adjust the paths to your own checked-out data.

```yaml
name: Release check
on: [pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: vova12345678910/batch-return-check@1d748d9740fe71799c6e541cdcad3268e86cbf13
        with:
          manifest: 'requests.jsonl'
```

## What the paid report adds

The paid example separates four IDs into two completions, one expired request and one missing result. Investigate missing results before retrying.

**Illustrative cost calculation** — At an assumed $0.02 per request, avoiding 2,000 duplicate completions saves $40. Actual charges depend on the workload.

## File format and limitations

Check a single OpenAI Batch API request manifest for missing or duplicate custom IDs and invalid request envelopes before uploading it. Requires Python 3.9+. Run locally with `python3 check.py requests.jsonl`. A clean input exits 0, invalid contents exit 1, and a file access failure exits 2. The provider separately validates model and endpoint-specific payloads.

## Reconcile a finished batch

Batch Return Ledger matches the downloaded output and error files to their original request IDs. It writes local HTML and JSON reports and can export the original bodies of retry candidates. Missing IDs stay out of that export.

[View the HTML report produced by the paid example](https://developer-release-checks.peakedart9.chatgpt.site/samples/batch-example.html).

**Sample guarantee.** On Python 3.9+, the included four-request fixture produces two completions, one expired retry candidate and one missing request.

[Get Batch Return Ledger · $39 perpetual organization license](https://app.lava.top/products/ba0be869-d50e-4cc5-a21f-a187ae6cd60f)

[Batch API file formats](https://developers.openai.com/api/docs/guides/batch)
