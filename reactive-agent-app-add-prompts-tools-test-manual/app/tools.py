import httpx


def calculate(what: str):
    try:
        return str(eval(what))
    except Exception as e:
        return f"Error in calculation: {str(e)}"


def get_cost(thing: str):
    thing = thing.lower()

    if thing == "pen":
        return "A pen costs $5"
    elif thing == "book":
        return "A book costs $20"
    elif thing == "stapler":
        return "A stapler costs $10"
    else:
        return "A random thing for writing costs $12."


def wikipedia(q: str):
    headers = {
        'User-Agent': 'ReActAgentBot/1.0 (example@example.com)'
    }

    try:
        response = httpx.get(
            'https://en.wikipedia.org/w/api.php',
            headers=headers,
            params={
                'action': 'query',
                'list': 'search',
                'srsearch': q,
                'format': 'json'
            }
        )

        data = response.json()
        results = data.get('query', {}).get('search', [])

        if not results:
            return "No results found."

        return results[0]['snippet']

    except Exception as e:
        return f"Error fetching Wikipedia data: {str(e)}"


# 🔥 Tool Registry
known_actions = {
    "calculate": calculate,
    "get_cost": get_cost,
    "wikipedia": wikipedia
}