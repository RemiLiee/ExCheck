import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_rule(path):
    # If path is relative, make it absolute based on BASE_DIR
    if not os.path.isabs(path):
        path = os.path.join(BASE_DIR, path)
    with open(path, 'r') as f:
        return json.load(f)


def load_rules():
    return [
        load_rule("rules/motor/zone1_exd.json"),
        load_rule("rules/motor/zone1_exe.json")
    ]


def find_rule_by_protection(protection):
    """Find the appropriate rule based on protection type"""
    rules = load_rules()
    for rule in rules:
        if rule['protection'] == protection:
            return rule
    return None


def evaluate_motor(input_data, rule):
    if input_data['zone'] != rule['zone']:
        return "NOT OK"

    if input_data['protection'] != rule['protection']:
        return "NOT OK"

    if input_data['temperature_class'] not in rule['requirements']['temperature_class']:
        return "NOT OK"

    if input_data['gas_group'] not in rule['requirements']['gas_group']:
        return "NOT OK"

    return "OK"


if __name__ == "__main__":
    test_input = {
        "zone": "1",
        "protection": "Ex d",
        "temperature_class": "T4",
        "gas_group": "IIB"
    }
    
    rule = find_rule_by_protection(test_input['protection'])
    if rule:
        result = evaluate_motor(test_input, rule)
        print("Result:", result)
    else:
        print("Error: No rule found for protection type", test_input['protection'])

