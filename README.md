# 🧪 Api Tester Cli

[![CI](https://github.com/Neaterry6/api-tester-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/api-tester-cli/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

API tester CLI — request collections, environments and assertions for CI.

Part of the open-source toolkit by [Neaterry6](https://github.com/Neaterry6): [site-crawl-auditor](https://github.com/Neaterry6/site-crawl-auditor) · [web-security-checker](https://github.com/Neaterry6/web-security-checker) · [authorized-pentest-toolkit](https://github.com/Neaterry6/authorized-pentest-toolkit) · [web-scraper-toolkit](https://github.com/Neaterry6/web-scraper-toolkit) · [static-site-builder](https://github.com/Neaterry6/static-site-builder) · [api-tester-cli](https://github.com/Neaterry6/api-tester-cli) · [image-optimizer-toolkit](https://github.com/Neaterry6/image-optimizer-toolkit) · [dev-utils-cli](https://github.com/Neaterry6/dev-utils-cli)

## ✨ Features

- **Collections** in plain JSON: method, URL, headers, JSON/body
- **Environments** with `{{variable}}` substitution (`--env KEY=VALUE`)
- **Assertions**: status, JSON path equals, header contains, body contains, max response time
- **CI-friendly**: pass/fail summary, `--json` report, non-zero exit on failure

## 📦 Install

Requires Python 3.10+. No third-party dependencies required.

```bash
git clone https://github.com/Neaterry6/api-tester-cli
cd api-tester-cli
pip install -e .
```

## 🚀 Usage

```bash
api-tester-cli collection.json --env base=https://api.example.com
api-tester-cli --url https://example.com --method GET
```

Run `api-tester-cli --help` for every option.

## ⚖️ Responsible use

Only use this tool on sites, APIs, files and systems you own or have explicit permission to work with. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
