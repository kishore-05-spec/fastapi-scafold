# Introduction 
TODO: Give a short introduction of your project. Let this section explain the objectives or the motivation behind this project. 

# Getting Started
TODO: Guide users through getting your code up and running on their own system. In this section you can talk about:
1.	Installation process
2.	Software dependencies
3.	Latest releases
4.	API references

## Development Requirements

- Python 3.12+
- uv (Python Package Manager)

## Installation

`make install`

## Runnning Localhost

`make run`

## Running Tests

`make test`

## Access Swagger Documentation

> <http://localhost:8080/docs>

Files related to application are in the `app` or `tests` directories.
Application parts are:

    app
    ├── api              - web related stuff.
    │   └── routes       - web routes.
    ├── core             - application configuration, startup events, logging.
    ├── models           - pydantic models for this application.
    ├── services         - logic that is not just crud related.
    ├── main.py          - FastAPI application creation and configuration.
    │
    tests                - pytest.


