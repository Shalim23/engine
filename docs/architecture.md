# Planned architecture

| Layer | Contents | Depends on |
|---|---|---|
| Wrappers | one module per third-party library | third-party code |
| Engine | ECS, math, physics, rendering, audio, assets | Wrappers |
| Editor | panels, command layer, MCP server | Engine, Wrappers |
| Demo game | gameplay | Engine |

## Build
| Part | Role |
|---|---|
| `tools/build.py` | runs `tools/setup.py`, then configures and builds |
| `tools/setup.py` | fills `.toolchain/` from the versions and hashes in `tools/toolchain.json` |
| `cmake/toolchain.cmake` | points CMake at `.toolchain/`; used by `CMakePresets.json` |
| `tools/env.ps1` | puts the toolchain into a PowerShell session |
| `.clangd`, `.zed/` | clangd settings and the debug configuration |
| `probe/` | toolchain test program, the only build target |
