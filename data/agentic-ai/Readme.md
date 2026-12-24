# Agentic AI attacks

This collection covers indicators and behavioral context for attacks involving agentic AI.

## Start here

| I need… | Open… |
| --- | --- |
| The full IOC candidate catalog | [Open `agentic_ai_iocs.csv`](agentic_ai_iocs.csv) |
| The analyst-approved registry | [Open `approved_iocs.csv`](approved_iocs.csv) |
| The original review snapshot, including behavioral context | [Open `pending_review.csv`](pending_review.csv) |
| STIX 2.1 export or TAXII setup | [Export STIX 2.1](#export-stix-21) · [Configure the TAXII 2.1 lab](../../docs/taxii-lab.md) |

The IP list and IOC catalog are **unverified and for analyst review only**. Keep them out of automatic blocking rules. Use [catalog status](catalog_status.json) to check the record counts and snapshot identifiers for the files on `main`.

## What each IOC file contains

| File | How it is used |
| --- | --- |
| [`pending_review.csv`](pending_review.csv) | The full review snapshot imported from the [ThreatDefence indicators CSV](https://github.com/ThreatDefence/agentic-attack-detections/blob/main/iocs/indicators.csv). It includes behavioral fingerprints and other context alongside IP addresses, domains, URLs, and hashes. |
| [`agentic_ai_iocs.csv`](agentic_ai_iocs.csv) | The refresh selects eligible exact-match indicators from `pending_review.csv`, checks their format, and carries forward their source details and `source_confidence` rating. That rating comes from the upstream feed. The generated rows remain pending analyst review, with `framework_confidence` and `malicious_confidence` left blank. |
| [`approved_iocs.csv`](approved_iocs.csv) | The SOC team's manual registry for IOCs collected from various sources and approved by an analyst. The automated refresh does not add entries here. |

## Download the IP list

1. Sign in to GitHub and open [Agentic AI IOC review in Actions](https://github.com/mitespsoc/Cyber-Threat-Intel-Hub/actions/workflows/update-agentic-iocs.yml).
2. Open a recent successful run on `main`. Under **Artifacts**, download `platform-neutral-review-ioc-feed`.
3. Extract the ZIP and open `review_ips.csv` for the public IPv4 and IPv6 subset. The same ZIP contains `review_iocs.csv` and `review_iocs.jsonl` for all exported IOC types, plus `feed_manifest.json` with counts and checksums.

Artifacts expire after seven days. To generate the files from the snapshot on `main`, download and extract the repository using **Code → Download ZIP**, or clone it. With Python 3.12 installed, open a terminal at the repository root and run:

```sh
python -m scripts.agentic_ai.export_ioc_feed --input data/agentic-ai/pending_review.csv --output review-feed
```

The IP list will be at `review-feed/review_ips.csv`. Pick a new output folder name each time you rerun the command.

## Export STIX 2.1

From the repository root, run:

```sh
python -m scripts.agentic_ai.export_stix --catalog-dir data/agentic-ai --output stix-export
```

The exporter checks the catalog against its snapshot and writes `stix-export/candidate-observables.stix.json` and a `manifest.json` with counts and checksums. The candidate bundle contains STIX Cyber-observable Objects for review. The exporter also writes `keyless-detection-only.stix.json`, which contains Indicators only when you supply a matching report with eligible current matches.

- For report configuration and bundle validation, follow the [STIX 2.1 export guide](../../docs/stix-export.md).
- For a client that polls a feed, follow the [TAXII 2.1 lab guide](../../docs/taxii-lab.md) to configure the local HTTPS endpoint, authentication, and collection. The service is a loopback-only lab prototype.
