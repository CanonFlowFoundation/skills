# Source review and attribution

## Research distillation

The [VERA example](../skills/engineering/research/cf-distill/references/vera.md) condenses a CanonFlow research exercise.
The [source register](source-register.json) identifies the original notes and observations by digest.
The example distinguishes a successful guard check from a correct business total.
It describes a proposed comparison. The collection includes no private lab data or upstream code.

## Freehand

[Microsoft Freehand](https://github.com/microsoft/FreeHand/tree/e8dfbed8698628f766c4ee719cbe7df94e4cf20e) informed the advice on context, tool output and cost.
The [source register](source-register.json) records the reviewed revision and file digests.
The packet checker implements the CanonFlow packet format independently.
The skill preserves local approval boundaries. It needs no upstream runtime or credentials.

## Existing skills

All 40 source skill folders are mapped in the migration map. Their entrypoints were rewritten to remove broken paths, stale router assumptions, overbroad triggers, unjustified correctness claims and preferences expressed as universal bans. The old README covered only part of the collection; its Windows-specific installation path and F#-only global constitution were not appropriate for this repository.

Supporting references were consolidated into focused decision guides. The source register inventories original resource paths, allowing retrieval from the pinned upstream revision without distributing competing stale instructions. The working-set catalogue/card/generator were retained with historical-candidate status, escaped HTML/script data, and no web-font dependency.

The Argu folder previously declared `argu-cli`; it now declares `fsharp-argu-idiomatic-cli`. Missing `references/` paths and an invalid forward-binding example were replaced with a CLI contract guide. C# no longer assumes one union representation works across all compilers. Shallow immutability, external decoding, cancellation, framework interop and bounded resource ownership are explicit throughout relevant languages.

## Assay sources

The source register records 13 primary source repositories, including the separate C# playground. FSharpAssay-Refresh is an alternate worktree of FSharpAssay and is not counted as another product. Reviewed README/contracts and applicable authoring profiles supply scope and evidence boundaries; this work did not rerun or requalify the Assay products.

Reusable Python/Rust/Swift authoring guidance is merged into the corresponding language skills rather than installed as competing duplicates. Kotlin's scoped PSI prototype and Dart's non-operational skill placeholder remain identified. HTML5Assay and STEAssay contribute authoring/evidence boundaries without importing brand policy, claiming certification or distributing protected vocabularies.

A source commit identifies repository history; a reviewed-file digest identifies the bytes actually consulted. `workingTreeDirtyAtReview` is retained because a commit alone cannot identify uncommitted local changes. These records are provenance, not signed attestations.

## PDF corpus

The user selected the parent `catalysts` directory after the requested `mybet` directory contained no PDFs. Ten files were inventoried, with eight unique byte identities: five books/surveys, one base architecture PDF, and two differently rendered architecture files. Two additional files are byte-identical copies of the base architecture.

All eight unique PDF texts were extracted locally for inspection. Review covered the works' organization and the sections relevant to the authored workflows; source maps identify representative checked pages and broader chapter routes. This is a task-oriented engineering synthesis, not a claim of exhaustive scholarly review of every page. Diagrams/layout can carry information beyond extracted text; no image-extraction completeness claim is made.

The base architecture contains 14 views. A4/BW and Dark files reflow related material over 24 and 33 PDF pages; a changed page count is not a new conceptual work. The base provides the common model, while the variants remain separately fingerprinted. No extra independent witness or new approval is inferred from a duplicate/rendering. Architecture APIs/storage remain proposals and novelty remains unassessed.

Each distinct work has one skill. Page references use one-based PDF positions and can differ from printed page numbers. Guidance is written in original language and distinguishes book concepts from modern engineering extensions, such as hybrid retrieval and authorization evaluation. The source register contains relative corpus filenames, hashes and page counts, never book text or a dependency on the author's absolute local paths.

## Database extension

Three additional PostgreSQL, DuckDB and OpenSearch skills use the separately recorded database Assay revisions and researched source/admission ledgers. Each skill is mirrored in its Assay repository and remains usable independently. See [database extension](database-assays.md) for scope, validation and explicit native/production distinctions. Initial PDF and 40-skill provenance records remain historical identities rather than being relabelled as new evidence.

## Refresh policy

Check current primary documentation for a package/API/toolchain at the time of use. A recorded source revision does not make a historical recommendation current. Revisit a skill when a concrete decision fails, an underlying contract changes, or new evidence demonstrates a gap; avoid accumulating universal rules from isolated incidents.
