# BloodRegulatory

Versioned regulatory provision comparison and explicit compliance-control impact screening.

An independent experimental CodeCounsel engineering tool written in [Blood](https://github.com/anomalyco/blood). No LLM, external API, database or network connection is required for analysis.

## Implemented in v0.1.0
- Provision graph from explicit references
- Added, removed and modified provisions
- Transitive change impact on linked controls
- Source/revision identity and calendar-date validation

## Quick start

Install Blood 0.0.26 and Clang 16+ using the official upstream instructions. The manifest pins the compiler. Then:

```sh
blood check
blood lint
blood test --engine vm
blood test --engine native
blood build -o bloodregulatory
./bloodregulatory analyze examples/input.json
bash scripts/smoke.sh ./bloodregulatory
```

The command reads a caller-supplied UTF-8 JSON file (maximum 1 MiB; regular file, no final-component symlink) and writes a versioned JSON report. The engine limits each top-level record collection to 256 records and reports excess as an input-limit diagnostic. Invalid arguments return 2; invalid input or I/O fails. A report can contain diagnostics even when the command succeeds. Check all diagnostics before relying on results. 

## API

`analyze(Input) -> Report` is the pure Blood engine. `run_json(str)` decodes the input and encodes the report. The public structs in `src/model.blood` define the field names and types. See [input example](examples/input.json) and [architecture](docs/ARCHITECTURE.md).

## Limitations

This is an early preview, not a production legal decision system. Inputs are explicitly structured records; the tool does not infer legal meaning or extract content from proprietary binary formats. No performance improvement has been claimed or measured. The Blood compiler is pre-alpha; do not use its unaudited cryptography or TLS in production. Use synthetic or authorised local files; do not commit client material.

## Roadmap
- [ ] Official-source ingestion and source rights
- [ ] Commencement/repeal histories and territorial scope
- [ ] Versioned regulatory applicability models
- [ ] Monitoring with reviewed source snapshots

## License

MIT. See [LICENSE](LICENSE). This is an independent project, not affiliated with Anomaly.
