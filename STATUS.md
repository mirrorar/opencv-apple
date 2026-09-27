---
project: opencv-apple
status: paused
priority: low
last_session: 2026-09-27
current_branch: main
tags: [swift, ios, opencv, spm, xcframework]
---

# opencv-apple
> Swift Package Manager distribution wrapper for OpenCV 4.3.0 xcframework (iOS).

## Current Focus
No active work. `4.3.0-mirrorar.1` (2026-09-27) added the native arm64 simulator slice. Possible follow-ups: macOS slices, a newer OpenCV.

## Last Accomplished
- [2026-09-27] Shipped `4.3.0-mirrorar.1` — arm64 simulator slice by retagging the device slice (`scripts/arm64-to-sim.py`); resolves issue #1.
- [2026-03-23] Shipped `4.3.0` — created `Package.swift` declaring a binary target pointing to `opencv2.xcframework.zip` hosted on GitHub Releases (commit `95b01ea`).

## Active Investigations

## Key Decisions
- Chose binary xcframework distribution over source compilation — avoids the multi-hour OpenCV build and keeps consumer package resolution fast.
- Chose GitHub Releases as the xcframework host — keeps the binary out of git history while staying in the same ecosystem.
- Chose `exact: "4.3.0"` as the pinning strategy in the README example — prevents silent breakage if a new version ships with API changes.
- arm64 simulator slice made by retagging the device objects rather than rebuilding OpenCV 4.3.0 from source — the simulator runs the exact code devices run, and 4.3.0's build scripts predate Apple Silicon.
- Repackaging tags take a `-mirrorar.N` suffix; published assets are never replaced.

## Blockers

## Next Steps
1. Assess adding a macOS slice (`arm64-macosx` + `x86_64-macosx`) and broadening `platforms` in `Package.swift`.
2. Consider tracking newer OpenCV releases (4.x or 5.x) under new version tags.

## Notes
- The xcframework zip checksum in `Package.swift` is `6b8c0026921b5cfd1cc9e295c7b2350a4d31eaf4a6dacd15294ec34fbca3903c` (`4.3.0-mirrorar.1`; `4.3.0` was `051744e7…`) — must match the hosted artifact exactly or SPM will reject the package.
- GitHub Releases download URL pattern: `https://github.com/mirrorar/opencv-apple/releases/download/<version>/opencv2.xcframework.zip`
