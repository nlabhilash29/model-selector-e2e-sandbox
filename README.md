# model-selector-e2e-sandbox

Sandbox for end-to-end tests of [model-selector](https://github.com/nlabhilash29/model-selector).

This repository holds the synthetic Acme ITSM sample agent. All names, tickets, and systems here are fictional. Test pull requests will be opened here and closed.

## Run the sample agent tests

The tests mock the model providers. They need no API keys and make no network calls.

```bash
python3 -m unittest discover -v
```

Node.js 22+ is used to exercise `anchor_extraction.ts` with a mocked `fetch`.

## Run model-selector audit

From a checkout of this repository, after installing model-selector:

```bash
model-selector audit .
```

For a keyless local run that uses the mock provider:

```bash
model-selector audit . --offline
```

The sample config lives in tests/model-selector.yaml so a fresh clone starts with the setup questions.
