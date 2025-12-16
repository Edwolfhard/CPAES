# inference_engine.py
# This file contains the forward chaining reasoning mechanism

from rules import RULES


def forward_chaining(user_facts):
    """
    This function compares user facts with expert rules.
    If all conditions in a rule match, the rule is fired.
    """

    matched_careers = []

    for rule in RULES:
        conditions = rule["conditions"]

        # Check if all conditions match user facts
        if all(user_facts.get(key) == value for key, value in conditions.items()):
            matched_careers.append(rule["career"])

    return matched_careers
