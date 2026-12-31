# BloodRegulatory

Versioned regulatory provision comparison and explicit compliance-control impact screening.

An independent experimental CodeCounsel engineering tool written in [Blood](https://github.com/anomalyco/blood). No LLM, external API, database or network connection is required for analysis.


## v0.3.0 workflow

Native source-identity and observed-date checks plus provision impact. Opt-in `scripts/monitor.py` snapshots supported official legislation.gov.uk XML, stores exact bytes/SHA-256 and compares provisions. `scripts/poll.py` performs one poll and stores changed revisions; configure your own serialized scheduled invocation and reviewed effective date. Official format: https://www.legislation.gov.uk/developer/formats/xml . Offline fixtures are tested.

```sh
blood build -o bloodregulatory
./bloodregulatory pro examples/pro.json
python3 scripts/local_ui.py ./bloodregulatory
```

The browser UI binds only to 127.0.0.1, defaults to port 8765, and keeps the exact JSON text including 64-bit integers. It is intentionally a local review interface, not a hosted multi-tenant service. The native MCP server also exposes `pro`; existing `analyze` and `advanced` remain compatible.

### WebAssembly (WASI)

```sh
blood build bloodregulatory.wasm.main --target wasm32-wasip1 -o bloodregulatory.wasm
node --no-warnings scripts/wasi_run.mjs bloodregulatory.wasm < examples/pro.json
```

The stdio-only WASI entry executes the same pure `pro` logic; external file and network adapters remain native/local. Requires a matching wasm-ld and Node.js with WASI support. It is not a browser-native WebAssembly UI.

**Limits:** Only bounded identified P1 provisions; not full CLML, extents, amendments, commencement or repeal interpretation. Text differences are candidates. Live monitoring not enabled or verified in this environment; date of observation is not legal effective date. One process per state directory; interrupted write may require manual review.

## Implemented in v0.1.0
- Provision graph from explicit references
- Added, removed and modified provisions
- Transitive change impact on linked controls
- Source/revision identity and calendar-date validation

## Implemented in v0.2.0

Provision/version comparisons, linked control impact, supplied effective dates, temporal and jurisdictional applicability screening with explicit unknown facts.

The local MCP stdio transport uses upstream Blood MCP packages. The original workflows are `analyze` and `advanced`; v0.3 adds `pro`.

Supply as_of, jurisdiction, known_tags, absent_tags and versioned provision applicability records. End dates are exclusive and missing end dates mean no declared end.

```sh
blood pkg fetch
blood build -o bloodregulatory
./bloodregulatory advanced examples/advanced.json
./bloodregulatory mcp
```

MCP client configuration (set the path to your built binary):

```json
{"mcpServers": {"bloodregulatory": {"command": "/absolute/path/bloodregulatory", "args": ["mcp"]}}}
```

MCP tools accept one `payload` field containing a JSON-encoded domain input. The resulting text is JSON. See `examples/input.json` and `examples/advanced.json`; use the matching golden reports to verify output.

**Scope:** No live source retrieval or determination of current law; users must supply reviewed snapshots, territorial applicability and commencement dates. Rules are screening only, not legal advice.

The same binary supports the original v0.1.0 `analyze` input and output unchanged.

## Quick start

Install Blood 0.0.28 and Clang 16+ using the official upstream instructions. The manifest pins the compiler. Then:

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

This is an early preview, not a production legal decision system. Inputs are explicitly structured records or the documented limited extraction inputs; the tool does not infer legal meaning. No performance improvement has been claimed or measured. The Blood compiler is pre-alpha; do not use its unaudited cryptography or TLS in production. Use synthetic or authorised local files; do not commit client material.

## Roadmap
- [ ] Official-source ingestion and source rights
- [ ] Commencement/repeal histories and territorial scope
- [ ] Versioned regulatory applicability models
- [ ] Monitoring with reviewed source snapshots

## Blood fleet

Part of the [BloodWorks](https://github.com/tarunag10/BloodWorks) Blood fleet — hub README, [catalog](https://github.com/tarunag10/BloodWorks/blob/main/catalog.json) and the generated [verification ledger](https://github.com/tarunag10/BloodWorks/blob/main/docs/FLEET_VERIFICATION.md).

<details>
<summary>All 30 Blood repositories</summary>

- [BloodWorks](https://github.com/tarunag10/BloodWorks) — hub: catalog, ledger, shared packages
- [Blood-AI-Switchboard](https://github.com/tarunag10/Blood-AI-Switchboard)
- [BloodAPI](https://github.com/tarunag10/BloodAPI)
- [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS)
- [BloodBenchmark](https://github.com/tarunag10/BloodBenchmark)
- [BloodBrowser](https://github.com/tarunag10/BloodBrowser)
- [BloodBuild](https://github.com/tarunag10/BloodBuild)
- [BloodCache](https://github.com/tarunag10/BloodCache)
- [BloodCode](https://github.com/tarunag10/BloodCode)
- [BloodContextForge](https://github.com/tarunag10/BloodContextForge)
- [BloodContract](https://github.com/tarunag10/BloodContract)
- [BloodDB](https://github.com/tarunag10/BloodDB)
- [BloodDeploy](https://github.com/tarunag10/BloodDeploy)
- [BloodDocument](https://github.com/tarunag10/BloodDocument)
- [BloodDrive](https://github.com/tarunag10/BloodDrive)
- [BloodEvidence](https://github.com/tarunag10/BloodEvidence)
- [BloodFlow](https://github.com/tarunag10/BloodFlow)
- [BloodGit](https://github.com/tarunag10/BloodGit)
- [BloodInference](https://github.com/tarunag10/BloodInference)
- [BloodLegalLint](https://github.com/tarunag10/BloodLegalLint)
- [BloodObserve](https://github.com/tarunag10/BloodObserve)
- [BloodQueue](https://github.com/tarunag10/BloodQueue)
- [BloodReason](https://github.com/tarunag10/BloodReason)
- [BloodRegulatory](https://github.com/tarunag10/BloodRegulatory)
- [BloodResearch](https://github.com/tarunag10/BloodResearch)
- [BloodStudio](https://github.com/tarunag10/BloodStudio)
- [BloodTerminal](https://github.com/tarunag10/BloodTerminal)
- [BloodTest](https://github.com/tarunag10/BloodTest)
- [BloodTransaction](https://github.com/tarunag10/BloodTransaction)
- [BloodVector](https://github.com/tarunag10/BloodVector)

</details>

## License

MIT. See [LICENSE](LICENSE). This is an independent project, not affiliated with Anomaly.
