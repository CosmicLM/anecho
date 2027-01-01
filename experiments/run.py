from anecho import circuits, observables
import os
import json
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("QBRAID_PERSONAL_API_KEY")
if not api_key:
    raise ValueError("QBRAID_PERSONAL_API_KEY environment variable is not set")

provider = circuits.provider

qc = circuits.ghz(3)
backend = provider.get_backend("aer_simulator")
job = backend.run(qc)
result = job.result()

with open("result.json", "w") as f:
    json.dump(result.to_dict(), f, indent=2)
    