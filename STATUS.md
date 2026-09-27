---
project: opencv-apple
status: paused
priority: low
last_session: 2026-04-26
current_branch: main
tags: [swift, ios, opencv, spm, xcframework]
---

# opencv-apple
> Swift Package Manager distribution wrapper for OpenCV 4.3.0 xcframework (iOS).

## Current Focus
No active work. The initial release (4.3.0) was shipped as a single commit on 2026-03-23. The package is functional and consumable via SPM. Potential follow-up work involves adding an arm64 simulator slice and macOS support.

## Last Accomplished
- [2026-03-23] Shipped `4.3.0` — created `Package.swift` declaring a binary target pointing to `opencv2.xcframework.zip` hosted on GitHub Releases (commit `95b01ea`).

## Active Investigations

## Key Decisions
- Chose binary xcframework distribution over source compilation — avoids the multi-hour OpenCV build and keeps consumer package resolution fast.
- Chose GitHub Releases as the xcframework host — keeps the binary out of git history while staying in the same ecosystem.
- Chose `exact: "4.3.0"` as the pinning strategy in the README example — prevents silent breakage if a new version ships with API changes.
- xcframework currently includes only `arm64-iphoneos` and `x86_64-iphonesimulator` slices; Apple Silicon simulators run via Rosetta.

## Blockers

## Next Steps
1. Evaluate whether an `arm64-iphonesimulator` slice should be added so Apple Silicon Macs run natively without Rosetta.
2. Assess adding a macOS slice (`arm64-macosx` + `x86_64-macosx`) and broadening `platforms` in `Package.swift`.
3. Consider tracking newer OpenCV releases (4.x or 5.x) under new version tags.

## Notes
- The xcframework zip checksum in `Package.swift` is `051744e74227bf4e2f1423a8143812e5a1624facdb37993d2a444aeb4198ce09` — must match the hosted artifact exactly or SPM will reject the package.
- GitHub Releases download URL pattern: `https://github.com/mirrorar/opencv-apple/releases/download/<version>/opencv2.xcframework.zip`
