# Game Dev Orchestrator 🎮

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[简体中文](README.zh-CN.md) · [Skill entrypoint](skills/game-dev-orchestrator/SKILL.md) · [Examples](examples/) · [Changelog](CHANGELOG.md)

An AI game development mentor for beginners and solo indie developers. Turn a rough idea into a playable game through **a single, continuous, tool-aware workflow** instead of managing a virtual studio full of separate roles.

The skill guides an AI coding agent to ask the right questions, recommend tools, provide copy-ready prompts when a separate tool is needed, execute authorized work when possible, and check the result before moving forward.

## What it does

- **Start from zero:** interactive game concept, references, genre, player fantasy, core loop, scope, and platform choices.
- **Route by context:** runtime device, engine, distribution channel, 2D/2.5D/3D, genre, project stage, and available tools are independent dimensions.
- **Progressive disclosure:** the agent loads the relevant workflow cards, not the entire knowledge base.
- **Natural production SOP:** ideation → design → graybox → playable slice → assets and gameplay → polish → launch and operations.
- **Tool-level guidance:** e.g. concept image → front/side/back views → image-to-3D draft → Blender refinement → topology, rigging, skinning → animation and engine tests.
- **Resume or repair:** inspect existing work, preserve accepted assets, route to the next available task, and use bounded playtest/improvement loops.
- **Evidence-based delivery:** requirements, task dependencies, deliverables, acceptance criteria, handoff and open blockers.

## Install

Review the skill before installing. Requires a client that supports the Agent Skills format. This skill does not itself install engines or plug-ins, call a paid API, or publish your game.

With the [skills CLI](https://github.com/vercel-labs/skills) (Node.js/npm required):

```sh
npx skills add KaiYe114/game-dev-orchestrator --skill game-dev-orchestrator
```

For a user-wide installation, add `-g`; choose the intended agent in the installer. For manual installation, clone/download this repository and copy the entire `skills/game-dev-orchestrator` directory into your client's supported skills folder (for Codex, e.g. project `.agents/skills/` or user `~/.agents/skills/`). Other clients may use different locations. Restart/reload or start a new conversation if the client has not discovered the new skill.

[Agent Skills specification](https://agentskills.io/specification) · [CLI installation reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

## Try it

Invoke the skill explicitly if your agent supports that syntax:

```text
$game-dev-orchestrator I'm a complete beginner. I'd like to make a small 2D
management game for WeChat Mini Games. Ask me one question at a time.
Help me define and test the core loop before building the full game.
```

```text
$game-dev-orchestrator Resume my existing Roblox game. Inspect the current
handoff and assets, preserve completed features, and give me the next
usable task batch with tools, acceptance criteria and evidence.
```

```text
$game-dev-orchestrator I'm making a 3D PC game in Unreal Engine. I have
a character's front, side and back reference views. Walk me through
3D generation, Blender refinement, rigging, skinning and animation tests.
```

The agent should recommend the next useful step based on the evidence you provide, not require you to know the names of game-development roles.

## Coverage

| Dimension | Included guidance |
|---|---|
| Engines | Unreal Engine, Roblox Studio, Cocos Creator, Unity, Godot, Web; custom/other engines via verification |
| Distribution | WeChat Mini Games, Roblox, PC/Steam, mobile and web |
| Art | 2D/2.5D, 3D characters, props, environments, animation, UI, audiovisual polish |
| Game design | Action, shooter, roguelite, racing, simulation, management, social, survival, RPG, puzzle, strategy, cards, tower defense and multiplayer |
| Workflow | New game, consultation, prototype, production, existing project, focused repair, release |

Coverage means reusable workflow guidance, **not** a verified engine integration or a promise to autonomously ship a complete game. Console and platform-specific requirements must be checked against current official documentation.

## Repository layout

```text
skills/game-dev-orchestrator/
  SKILL.md              # Entry point and routing rules
  references/           # 39 selectively loaded knowledge cards
  scripts/              # Optional offline Python tools and tests
  templates/            # Project profile, work card and WBS
examples/               # Synthetic example profiles
```

Optional helper scripts require Python 3, standard library only. From the repository root:

```sh
python skills/game-dev-orchestrator/scripts/route.py examples/wechat-2d.json
python skills/game-dev-orchestrator/scripts/inspect_project.py /path/to/project
python -m unittest discover -s skills/game-dev-orchestrator/scripts -p "test_*.py" -v
```

See [validation and limitations](VALIDATION.md) for what has actually been tested.

## Design principles

One mentor, no department walls. Reuse existing files and decisions. Explain unfamiliar terms in context. Ask only meaningful questions. Batch small edits and validate at meaningful milestones. Treat AI-generated assets as drafts until checked. Do not treat a compiled project, a screenshot, or a simulated run as a successful player experience.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Report an incorrect route, unclear instruction, missing workflow, or broken tool reference with a minimal anonymized example. Never include secrets, private repository material, or third-party assets without permission.

Third-party products and references remain subject to their own terms and licenses. They are not bundled or endorsed.

## License

[MIT](LICENSE). The original skill and helper code may be reused under the MIT terms; linked third-party resources keep their own licenses.
