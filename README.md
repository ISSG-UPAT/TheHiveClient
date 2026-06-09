# TheHive Python Client

Minimal Python client implementing the endpoints from the provided Postman collection.

## Description of the SAND5G Project

5G -and beyond- networks provide a strong foundation for EU's digital transformation and are becoming one of the Union's key assets to compete in the global market.

Securing 5G networks and the services running on top of them requires high quality technical security solutions and also strong collaboration at the operational level.

https://sand5g-project.eu

<img src="https://sand5g-project.eu/wp-content/uploads/2024/06/SAND5G-logo-600x137.png" alt="SAND5G" width="300" height="68">

## Usage

```python
from thehive_client import TheHiveClient

client = TheHiveClient(base_url="http://localhost:9000", api_token="YOUR_TOKEN")

# show current user
user = client.get_current_user()

# create a case
case = client.create_case({
    "title": "test case",
    "description": "Source: Postman demonstration\nScenario: Suspicious sign-in.",
    "severity": 2,
    "tags": ["postman", "notification"]
})

# fetch created case (id or _id may be returned)
case_id = case.get("id") or case.get("_id")
if case_id:
    details = client.get_case(case_id)

# update case
client.update_case(case_id, {"status": "Resolved", "summary": "Case Closure via client"})
```

## Configuration

Copy and edit `src/thehive_config.json`:

```json
{
  "base_url": "http://ip:port",
  "api_token": "API_TOKEN"
}
```

YAML format (`thehive_config.yaml`) is also supported if PyYAML is installed.

## PoC script

`src/thehive_poc.py` demonstrates the full create → retrieve → close lifecycle:

```bash
python src/thehive_poc.py
# or with a custom config path
python src/thehive_poc.py /path/to/config.json
```

## Install requirements

```bash
pip install -r requirements.txt
```

## API endpoints

| Method  | Path                   | Client method                          |
| ------- | ---------------------- | -------------------------------------- |
| GET     | `/api/user/current`    | `get_current_user()`                   |
| POST    | `/api/case`            | `create_case(payload)`                 |
| GET     | `/api/case/{caseId}`   | `get_case(case_id)`                    |
| PATCH   | `/api/case/{caseId}`   | `update_case(case_id, payload)`        |

## Contributors

- [Panagiotis Papaioannou](https://github.com/papajohn-uop)
