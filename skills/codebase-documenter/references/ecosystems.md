# Ecosystem-specific analysis

Use installed project-native tools and pinned versions; inspect scripts before running. Commands are examples, not blanket authorization; build/test/install commands can mutate state or contact services. Prefer the repository's CI equivalents in a safe environment.

| Ecosystem | Discovery signals | Verification examples | Hidden references |
|---|---|---|---|
| .NET / C# | Roslyn analyzers, project/package references, IDE semantic usage | `dotnet build -c Release`, `dotnet test -c Release` | DI, reflection, EF Core, serializers, ASP.NET routing, source generators |
| JS / TS | TypeScript diagnostics, bundler graph, package scripts, installed Knip if configured | `npm run build`, `npm test` or existing pnpm/yarn equivalents | dynamic import, exports, JSX, CSS, Next.js file conventions, peer deps |
| Python | configured Ruff/Pyright, module imports, entry points | `python -m pytest`, configured type/lint checks | importlib, decorators, plugin entry points, Django discovery |
| Java / Kotlin | IDE/compiler usage, Maven/Gradle dependency analysis | `./mvnw verify` or `./gradlew check` | Spring DI, reflection, SPI, annotation processing |
| Go | package graph, installed staticcheck | `go test ./...`, project build | build tags, interfaces, cgo, embed |
| Rust | compiler warnings, Cargo dependency graph | `cargo test`, project feature-matrix builds | features, macros, build scripts, exported crates |
| PHP / Ruby | configured static analyzers, composer/bundler graphs | existing test/build scripts | convention loading, framework routing, service container |
| SQL Server / PostgreSQL / MySQL | approved catalog queries, query history, scheduled job inventory | existing non-production integration tests | dynamic SQL, external reporting, functions/triggers, permissions, jobs |

For monorepos, include workspace dependency graphs, shared packages, integration jobs and release boundaries. For libraries, protect published APIs regardless of internal use. For applications, check optional features, deployment variants and operational paths. Do not run tests against production data.

Use the selected tool only for the specific task; confirm version, flags, project scope and output before interpreting results.
