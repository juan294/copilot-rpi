# copilot-rpi

A Research, Plan, Implement, and Validate blueprint for GitHub Copilot.

[![Markdown lint](https://github.com/juan294/copilot-rpi/actions/workflows/markdown-lint.yml/badge.svg)](https://github.com/juan294/copilot-rpi/actions/workflows/markdown-lint.yml)
[![GitHub release](https://img.shields.io/github/v/release/juan294/copilot-rpi)](https://github.com/juan294/copilot-rpi/releases/latest)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Validate](https://github.com/juan294/copilot-rpi/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/juan294/copilot-rpi/actions/workflows/validate.yml)

Install native skills, specialist agents, and scoped instructions in a repository. The installer previews changes before applying them and preserves project customizations.

<!-- markdownlint-disable-next-line MD033 -->
<a href="https://chapa.thecreativetoken.com/u/juan294"><img src="https://chapa.thecreativetoken.com/u/juan294/badge.svg" alt="Juan González’s Chapa impact badge" width="100%" /></a>

## Get started

You need Git, Python 3.11 or newer, and a [supported Copilot client](docs/compatibility.md).

```sh
git clone https://github.com/juan294/copilot-rpi.git
cd copilot-rpi
```

Use the [setup checklist](templates/setup-checklist.md) to choose a client profile, render its package, and review the install plan. Start with `/rpi-research` in a qualified client. Use the [3.0 migration guide](docs/migrations/v3.md) for an existing installation or an adapted copy of this blueprint.

## Documentation

- [Workflow guide](GUIDE.md), [methodology](methodology/README.md), and [examples](examples/README.md)
- [Project overlays](docs/project-overlay.md) and [optional client controls](docs/native-policy.md)
- [Contributing](CONTRIBUTING.md), [security](SECURITY.md), and [changelog](CHANGELOG.md)

## License

[MIT](LICENSE). The RPI method builds on [HumanLayer’s ACE-FCA work](https://humanlayer.dev/).
