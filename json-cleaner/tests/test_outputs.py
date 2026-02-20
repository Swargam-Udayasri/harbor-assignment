from pathlib import Path
import json

# Check output file exists
output_path = Path("/app/output.json")
assert output_path.exists(), "output.json not found"

# Validate contents
data = json.loads(output_path.read_text())

assert len(data) > 0, "No records found"

for user in data:
    assert user["active"] is True, "Inactive user found"

# Create reward file (Harbor scoring requirement)
reward_path = Path("/app/reward.json")
reward_path.write_text(json.dumps({"reward": 1.0}))

print("All tests passed.")
