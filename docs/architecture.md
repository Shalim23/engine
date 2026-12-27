# Planned architecture

| Layer | Contents | Depends on |
|---|---|---|
| Wrappers | one module per third-party library | third-party code |
| Engine | ECS, math, physics, rendering, audio, assets | Wrappers |
| Editor | panels, command layer, MCP server | Engine, Wrappers |
| Demo game | gameplay | Engine |
