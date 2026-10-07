import json

python_data = {'name': 'Sonam', 'roll':101 }

json_data = json.dumps(python_data)

print(json_data)



json_data = '{"name": "Sonam", "roll": 101}'

python_data = json.loads(json_data)

print(python_data)