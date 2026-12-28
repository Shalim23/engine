# engine

Repository instructions take precedence over global instructions.

## Docs
Read the decisions and architecture before changing code.
- [docs/decisions.md](docs/decisions.md): requirements and choices
- [docs/architecture.md](docs/architecture.md): design
- [docs/roadmap.md](docs/roadmap.md): next step and milestones
- [docs/gotchas.md](docs/gotchas.md): traps and workarounds

## Build
Needs an installed Python 3.9 or newer. From the repository root:

```powershell
python tools\build.py
```

It installs what is missing from the toolchain, then configures and builds. Run it once before opening the project in Zed. To get `cmake` and `clang` by name in a PowerShell session, run `.\tools\env.ps1`.

## Code generation
- Before any code, agree on interfaces, interaction points and the list of steps.
- Generate code only when asked: one step per request, then stop.
- A step is one logical unit of at most about 50 changed lines, without compressing code to fit.
- Split an oversized step before writing it.
- Each step builds and comes with a way to check it.
- After a feature is finished, explain how its parts connect.

## Code style
- Format C++ with `.clang-format`.
- Use brace initialization, except where it cannot compile or changes the meaning (`nlohmann::json`, container size constructors).
- Function bodies go in `.cpp` files, except where importers need them: templates, `constexpr`, `consteval` and deduced return types.

## Comments
- No comments: code explains itself.
- A comment of a couple of lines explaining a decision is added only when the owner explicitly asks.
- Exception: public interfaces may have short, precise comments with no extra wording.

## Tests
- Before writing tests, AI drafts a list of behaviors from the agreed design, one line each, and the owner edits and approves it.
- Each test is named after its line.
- A fresh agent writes the tests from that list without seeing the implementation.
- Each new test must fail when the code it checks is missing or broken.
- No size limit. Cover every listed behavior; each test catches a distinct failure.

## Commits
- No AI co-author trailers.

## Documentation rules
- No redundant or unnecessary text.
- Describe only the current state; update or delete outdated text.
- History belongs only in `docs/decisions.md`, kept minimal.
- Each fact lives in one file; other files link to it.
- A change that affects a decision updates `docs/decisions.md` in the same commit.
- No local paths or personal details: the repository is public.
