# Cyber Threat Intel Hub

Cyber Threat Intel Hub is a central repository for indicators of compromise (IOCs) across threat campaigns and emerging attack trends. It gives security analysts a place to track where indicators came from, review them, and share them in formats such as CSV and STIX 2.1.

## IOC collections

- [Agentic AI attacks](data/agentic-ai) — IP addresses, domains, URLs, file hashes, and behavioral context. [IP list](data/agentic-ai/README.md#download-the-ip-list) · [IOC catalog](data/agentic-ai/agentic_ai_iocs.csv) · [STIX 2.1 setup](data/agentic-ai/README.md#export-stix-21)
- [NemesIIS attacks](data/NemesIIS) — indicators associated with CVE-2026-142748. [IOC catalog](data/NemesIIS/nemesiis_iocs.csv) · [Sources and review guidance](data/NemesIIS/README.md)

As new campaigns and trends are added, this section will link to their data, sources, and usage instructions.

### Export STIX 2.1

From repository folder, run:

```sh
python -m scripts.agentic_ai.export_stix --catalog-dir data/agentic-ai --output stix-export
```

The exporter checks the catalog against its snapshot and writes `stix-export/candidate-observables.stix.json` and a `manifest.json` with counts and checksums. The candidate bundle contains STIX Cyber-observable Objects for review. The exporter also writes `keyless-detection-only.stix.json`, which contains Indicators only when you supply a matching report with eligible current matches.

- For report configuration and bundle validation, follow the [STIX 2.1 export guide](docs/stix-export.md).
- For a client that polls a feed, follow the [TAXII 2.1 lab guide](docs/taxii-lab.md) to configure the local HTTPS endpoint, authentication, and collection. The service is a loopback-only lab prototype.
