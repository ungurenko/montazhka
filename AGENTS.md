# Navigation for coding agents

Native macOS editor: Swift, SwiftUI and AVFoundation. Start with the row that
matches the task; paths below are relative to this repository.

| Task | First source |
|---|---|
| Build, tests and architecture | [README development guide](README.md#для-разработчика-и-ai-агентов), [test runner](scripts/test.sh) |
| Editor state and interactions | [EditorController](Sources/Montazhka/Engine/EditorController.swift), [Views](Sources/Montazhka/Views) |
| Drag-and-drop video import | [DroppedVideoLoader](Sources/Montazhka/Support/DroppedVideoLoader.swift) |
| Agent commands and protocol | [AgentCommand](Sources/Montazhka/Agent/AgentCommand.swift), [Agent API](docs/AGENT-API.md) |
| Performance work | [latest implementation report](docs/PERFORMANCE-REVIEW.md#реализация-шести-пунктов-ускорения); dates, baselines and test limits belong to each report |

Use the repository scripts from README for builds and tests. Choose focused
checks for the affected behavior. [Lint](scripts/lint.sh) includes
[document-route validation](scripts/check-agent-docs.py) and runs in CI.
Historical audit/performance reports describe their recorded baseline; verify
current code and measurements before treating a finding as still open.
Preserve unrelated local changes. Installing an app, publishing a release and
changing user data require authorization for that action.
