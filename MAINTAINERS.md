# Maintaining this repository

**Releases are squashed: one clean commit per release.** Each release (v1.2, v1.3, ...) is published as a single commit
built from a clean export of the package, tagged with its version. The repository does not keep the working history
between releases, so logs, drafts and superseded files never accumulate here.

Before a release:

1. Build the export from the final package files only (code, aggregate results, case files, tests, the final paper PDF).
2. Scan the export for per-firm licensed values (Sharadar fundamentals and ticker dates), identifiers, credentials,
   local paths and working notes; publish only if the scan finds nothing.
3. Run `pytest tests` on the export.
4. Replace `main` with the new single commit and tag it; remove tags of earlier releases from the branch list only if
   they point to history that is no longer published.

What is never committed (see `.gitignore`): licensed or per-firm data, intermediate files under `analysis/out/`,
logs, drafts, previous versions of files, keys and tokens. Earlier versions of a file are in the tagged releases that
ship them; they are not kept as copies in the tree.
