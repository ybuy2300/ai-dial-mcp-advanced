# MCP Server for User Managment Service (USM)


### Run User Management Service via docker
```bash
$ docker compose up -d
```

Swagger for UMS
http://localhost:8041/docs

### Retrieve  ip address

Get ip address as localhost doesn't work

```bash
$ ipconfig getifaddr en0 
```
Example:

192.168.1.24


Substitute ip address in Postman Collection

### Run MCP server

```bash
$ uvicorn mcp_server.server:app --host 0.0.0.0 --port 8006 --reload --log-level debug
```

Example of successful run

```
INFO:     Will watch for changes in these directories: ['/Users/Yuriy_Buy/IdeaProjects/DAIL/ai-dial-mcp-advanced']
INFO:     Uvicorn running on http://0.0.0.0:8006 (Press CTRL+C to quit)
INFO:     Started reloader process [21509] using StatReload
INFO:     Started server process [21511]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```