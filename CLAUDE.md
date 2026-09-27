# CLAUDE.md — opencv-apple

## Project type + stack

This is a **Swift Package Manager binary distribution package**. It contains no Swift source files — the sole artifact is a `Package.swift` that declares a binary target pointing to a prebuilt `opencv2.xcframework.zip` hosted on GitHub Releases. Consumers add this package as a dependency to get OpenCV in their iOS apps without compiling OpenCV from source.

- Language: Swift (Package.swift only; no application code)
- Swift tools version: 5.9
- Minimum platform: iOS 15
- Binary format: XCFramework (zipped, checksum-verified by SPM)

## Build / test commands

| Command | When to run | Approval needed? |
|---------|-------------|-----------------|
| `swift build` | Verify Package.swift parses and the binary resolves | No — safe, read-only network fetch |
| `swift package resolve` | Force-resolve dependencies | No |
| `swift test` | No tests exist; will succeed vacuously | No |

**Never run without explicit user approval:**
- Any `git push` or `gh release` command — releasing a new version or uploading xcframework artifacts
- Any `git tag` — version tags trigger consumer package updates

## Code conventions

- `Package.swift` is the entire codebase. Keep it minimal; do not add source targets.
- Version tags follow the upstream OpenCV version (e.g., `4.3.0`). A repackaging of the same upstream build takes a `-mirrorar.N` suffix (`4.3.0-mirrorar.1`), because a published asset is never replaced. Do not invent upstream version numbers.
- When updating the xcframework artifact, the `checksum` field in `Package.swift` **must** be recomputed with `swift package compute-checksum <path-to.zip>` and updated atomically with the URL.
- `platforms` in `Package.swift` must be updated if new slices (macOS, visionOS, tvOS) are added to the xcframework.

## Gotchas

- **Checksum mismatch = broken package for all consumers.** If the zip at the URL and the checksum in `Package.swift` diverge (e.g., the release asset was replaced), SPM will refuse to resolve the package for everyone. Never replace a release asset in-place; create a new release instead.
- **The arm64 simulator slice is a retagged device slice** (since `4.3.0-mirrorar.1`), built by `scripts/arm64-to-sim.py` — see README. OpenCV 4.3.0 cannot be built for arm64-simulator from source without patching its toolchain.
- **No source in this repo.** Do not create Swift source files here. The library surface is entirely OpenCV's C++/ObjC API exposed by the xcframework itself.
- **`Package.swift` swift-tools-version must stay ≥ 5.3** for binary target support. Do not downgrade it.

## Out of scope (require explicit user approval)

- Modifying or rebuilding the xcframework binary itself
- Publishing new GitHub Release tags or uploading release assets
- Adding macOS, tvOS, or visionOS platform support
- Upgrading to a newer OpenCV version
- Any changes that affect the public package URL or checksum
