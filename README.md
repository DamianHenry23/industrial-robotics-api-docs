# Industrial Robotics API Documentation Pipeline

> **Docs-as-Code Pipeline** | Automated OpenAPI & Sphinx documentation generation for industrial robotic cell controllers.

[![Deploy Sphinx API Docs](https://github.com/damgit0506-beep/industrial-robotics-api-docs/actions/workflows/deploy-docs.yml/badge.svg)](https://github.com/damgit0506-beep/industrial-robotics-api-docs/actions)
[![Live Documentation](https://img.shields.io/badge/Docs-GitHub%20Pages-blue)](https://damgit0506-beep.github.io/industrial-robotics-api-docs/)

---

## Project Overview

This project demonstrates a modern **Docs-as-Code** workflow designed for industrial automation and robotics software environments.

Instead of manually maintaining static manuals, this repository uses an automated CI/CD pipeline to ingest raw **OpenAPI 3.0** specifications and render a live, customer-facing API reference using **Sphinx** and the **Furo** theme.

---

## 🌐 Live Demo

**👉 [View the Live API Reference Site](https://damgit0506-beep.github.io/industrial-robotics-api-docs/)**

---

## Tech Stack & Tools

- **Specification Standard:** OpenAPI 3.0 (YAML)
- **Static Site Generator:** Sphinx (`sphinxcontrib-openapi`, `myst-parser`)
- **Theme:** Furo
- **CI/CD Pipeline:** GitHub Actions (`deploy-docs.yml`)
- **Hosting:** GitHub Pages
- **Language/Environment:** Python 3.10+

---

## Architecture & Data Flow

1. OpenAPI YAML files are stored in `specs/`
2. GitHub Actions pipeline triggers on push
3. Sphinx ingests OpenAPI specs using `sphinxcontrib-openapi`
4. HTML documentation is generated using the Furo theme
5. Output is deployed automatically to GitHub Pages


## Local Development

### 1. Clone the Repository

```bash
git clone https://github.com/damgit0506-beep/industrial-robotics-api-docs.git

cd industrial-robotics-api-docs

## 2. Set Up Virtual Environment & Activate

python -m venv venv

# On Windows (Git Bash):
source venv/Scripts/activate

# On macOS/Linux:
source venv/bin/activate

## 3. Install Dependencies

pip install "sphinx<9.0" sphinxcontrib-openapi myst-parser furo

## 4. Build Documentation Locally

sphinx-build -b html . _build/html

## Licence 

This project is created for my portfolio.

