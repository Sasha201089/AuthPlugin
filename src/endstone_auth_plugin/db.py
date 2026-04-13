import orjson
from pathlib import Path

def get_player_data(player_name, path):
    with open(path, "rb") as f:
        data = orjson.loads(f.read())
        if player_name in data:
            return data[player_name]
        else:
            return {"error" : "Игрока не существует"}

def write_player_data(player_name, path, d):
    with open(path, "rb") as f:
        data = orjson.loads(f.read())
    with open(path, "wb") as f:
        if player_name in data:
            data[player_name] = d
            f.write(orjson.dumps(data))
            return {"status" : "ok"}
        else:
            return {"error" : "Игрока не существует"}

def register_player_data(player_name, path):
    with open(path, "rb") as f:
        data = orjson.loads(f.read())
    with open(path, "wb") as f:
        base_data = {"password" : ""}
        data[player_name] = base_data
        f.write(orjson.dumps(data))
        return {"status" : "ok"}

def write_and_register_player_data(player_name, path, d):
    with open(path, "rb") as f:
        data = orjson.loads(f.read())
    with open(path, "wb") as f:
        data[player_name] = d
        f.write(orjson.dumps(data))
        return {"status" : "ok"}

def player_in_db(player_name, path):
    with open(path, "rb") as f:
        data = orjson.loads(f.read())
        if player_name in data:
            return True
        else:
            return False

def create_json(path):
    if not path.exists():
        with open(path, "wb") as f:
            f.write(orjson.dumps({}))



