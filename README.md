# Product Managment REST API

This project presents an asynchronous API for managing products using **FastAPI**, **Pydantic** for data validation, and **PostgreSQL** with connection pooling, hosted via **Neon**.

## Prerequisites

This project uses the modern `pyproject.toml` standard for dependency management and requires the `uv` tool to manage the environment.

**Ensure `uv` is installed** globally on your system. If not, follow the official installation guide for [`uv`](https://docs.astral.sh/uv/).

## Setup

1.  **Install project dependencies**

    ```sh
    uv sync
    ```

2.  **Setup env variables**

    ```sh
    cp .env.example .env
    ```


3.  **Start app in dev mode**

    ```sh
    uv run uvicorn app.main:app --reload
    ```

4.  **Visit OpenAPI docs in browser**

    ```sh
    open http://localhost:8000/docs
    ```

## Development

1. Setup your editor to work with [ruff](https://docs.astral.sh/ruff/editors/setup/) and [ty](https://docs.astral.sh/ty/editors/).

2. Install the [justfile extension](https://just.systems/man/en/editor-support.html) for your editor, and use the provided `./justfile` to run commands.


## Tech Stack

- `FastAPI` : A Web / API framework
- `AsyncPG` : An asynchronous PostgreSQL client
- `Uvicorn` : An ASGI server for our app
- `Loguru` : A logging library
- `Python-dotenv` : To load environment variables from a .env file
