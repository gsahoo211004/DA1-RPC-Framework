import json

def validate_types(data):
    """
    Validates incoming student profile data.
    Raises TypeError if incorrect types are found.
    """

    if not isinstance(data["name"], str):
        raise TypeError("name must be a string")

    if not isinstance(data["id"], int):
        raise TypeError("id must be an integer")

    if not isinstance(data["grades"], list):
        raise TypeError("grades must be a list")

    for grade in data["grades"]:
        if not isinstance(grade, int):
            raise TypeError("Each grade must be an integer")


def marshal_request(method, params):
    return json.dumps({
        "method": method,
        "params": params
    })


def unmarshal_request(request_str):
    return json.loads(request_str)
