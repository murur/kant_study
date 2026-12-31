# 확인표 12줄을 차례로 열어 보는 파일이에요. 고치지 않아요.
# 서버를 켜지 않아도 돼요. 실행: uv run check.py
import os
import re
import sys
import traceback
from pathlib import Path

PROJECT = "lost-items"  # 수강생이 만드는 폴더
MODEL = "item"  # models 폴더 안의 파일 이름. .py는 빼요
ROUTER = "items"  # routers 폴더 안의 파일 이름. .py는 빼요
FIRST = "/items"  # 처음 만드는 주소
COUNT = 12  # 확인표의 줄 수

HERE = Path(__file__).resolve().parent
DOT = f"점(.)으로 시작하지 말고 from models.{MODEL}처럼 폴더 이름부터 적어요."
MOVE = {"models.py": f"models/{MODEL}.py", f"{ROUTER}.py": f"routers/{ROUTER}.py"}


def my_files():
    """check.py 아래 폴더에 있는 내 파이썬 파일. .venv처럼 직접 만들지 않은 폴더는 빼요."""
    if not (HERE / "pyproject.toml").exists():
        return []  # 프로젝트 폴더가 아니면 뒤지지 않아요
    result = []
    for folder, inside, names in os.walk(HERE):
        inside[:] = [d for d in inside if d[0] not in "._" and d not in ("venv", "node_modules", "tests")]
        if Path(folder) != HERE:
            result += [(Path(folder) / name).relative_to(HERE) for name in names if name.endswith(".py")]
    return sorted(result)


def stop_without_main():
    """main.py가 옆에 없을 때 무엇을 옮길지 알려 줘요."""
    below = [path for path in my_files() if path.name == "main.py"]
    print("main.py가 check.py 옆에 없어서 검사하지 못했어요.")
    print(f"      check.py가 있는 폴더: {HERE}")
    if below:
        print(f"      찾은 main.py: {below[0].as_posix()}")
        print(f"      할 일: {below[0].parent.as_posix()} 폴더 안의 파일과 폴더를 모두 check.py 옆으로 옮겨요.")
    elif (HERE.parent / "main.py").exists():
        print(f"      찾은 main.py: {HERE.parent / 'main.py'}")
        print("      할 일: check.py를 main.py 옆으로 옮겨요.")
    elif (HERE / PROJECT / "main.py").exists():
        print(f"      찾은 main.py: {PROJECT}/main.py")
        print(f"      할 일: check.py를 {PROJECT} 폴더로 옮겨요.")
    else:
        print(f"      할 일: check.py를 {PROJECT} 폴더에 넣고, main.py 이름이 맞는지 봐요.")
    sys.exit(1)


def warn_files(made):
    """폴더로 나누지 않았으면 알려 주기만 해요. 점수는 바뀌지 않아요."""
    beside = sorted(p.name for p in HERE.glob("*.py") if not re.match(r"main\.|check\.|test_|conftest", p.name))
    if beside:
        where = f"{', '.join(beside)}가 main.py 옆에 있어요."
        moves = [f"{name}는 {MOVE[name]}로" for name in beside if name in MOVE]
        todo = ", ".join(moves) or "모델은 models 폴더로, router는 routers 폴더로"
    elif made and all(path.name == "__init__.py" for path in my_files()):
        where, todo = "코드가 모두 main.py에 있어요.", f"모델은 models/{MODEL}.py로, 주소는 routers/{ROUTER}.py로"
    else:
        return
    print(f"알림: {where} 점수에는 영향이 없지만, 이 과제에서는 코드를 폴더로 나눠요.")
    print(f"      할 일: {todo} 옮기고 import를 고쳐요.")
    print()


def place(error):
    """오류가 난 내 파일과 줄 번호를 찾아요."""
    if isinstance(error, SyntaxError) and error.filename:
        spots = [(error.filename, error.lineno)]
    else:
        spots = [(frame.filename, frame.lineno) for frame in reversed(traceback.extract_tb(error.__traceback__))]
    for name, line in spots:
        path = Path(name)
        if path.is_relative_to(HERE) and path.name != "check.py" and ".venv" not in path.parts:
            return f"{path.relative_to(HERE).as_posix()} {line}번째 줄"
    return ""


def advice(error):
    """import가 틀렸을 때 할 일을 한 줄로 알려 줘요."""
    if not isinstance(error, ImportError):
        return ""
    if "relative import" in str(error):
        return DOT
    if "circular import" in str(error):
        return "두 파일이 서로 import하고 있어요. 한쪽 import를 지워요."
    name = re.search(r"import name '(\w+)'", str(error))
    module, wanted = error.name or "", name[1] if name else ""
    top, _, rest = module.partition(".")
    if top in ("fastapi", "pydantic"):
        return "1단계의 uv add를 실행했는지 확인하고, uv run check.py로 실행해요."
    if module == "main" and place(error):
        return "main.py는 import하지 마세요. 그 줄을 지워요."
    if module == "main":
        moved = [path.as_posix() for path in my_files() if path.name == "main.py"]
        more = f" {moved[0]}에 만들었다면 그 폴더 안의 파일과 폴더를 check.py 옆으로 옮겨요." if moved else ""
        return "main.py에 FastAPI 앱이 app이라는 이름으로 있는지 봐요." + more

    file, folder = HERE / f"{top}.py", HERE / top
    if file.exists() and folder.is_dir():
        return f"{top}.py와 {top} 폴더가 둘 다 있어요. 내용을 폴더 안의 파일로 옮기고 {top}.py는 지워요."
    if file.exists():
        if rest:
            return f"{top}.py를 {top} 폴더 안의 {rest}.py로 옮겨요."
        return f"{top}.py에 {wanted}가 있는지, 철자가 같은지 확인해요."
    if folder.is_dir():
        inside = sorted(path.stem for path in folder.glob("*.py") if path.stem != "__init__")
        if rest in inside:
            return f"{top}/{rest}.py에 {wanted}가 있는지, 철자가 같은지 확인해요."
        if rest and (HERE / rest.split(".")[0]).is_dir():
            return DOT
        for stem in inside:
            text = (folder / f"{stem}.py").read_text("utf-8", errors="replace")
            if wanted and re.search(rf"^(class |def )?{wanted}\b", text, re.M):
                return f"파일 이름까지 적어요. from {top}.{stem} import {wanted}"
        if rest and not inside and (folder / "__init__.py").exists() and (folder / "__init__.py").stat().st_size:
            return f"{top}/__init__.py에 적은 코드를 {top}/{rest}.py로 옮기고, __init__.py는 비워 둬요."
        names = ", ".join(f"{stem}.py" for stem in inside) or "없어요"
        return f"{top} 폴더의 파일 이름과 import에 적은 이름이 같은지 봐요. 지금 있는 파일: {names}"
    moved = [path for path in my_files() if path.stem == top]
    if moved:
        return f"파일이 {moved[0].as_posix()}에 있어요. from {'.'.join(moved[0].parent.parts)} import {top}로 적어요."
    inner = [path.parent for path in my_files() if path.parent.name == top]
    if inner:
        return f"{inner[0].as_posix()} 폴더를 main.py 옆으로 옮겨요."
    if rest:
        return f"main.py 옆에 {top} 폴더를 만들고, 그 안에 {rest}.py를 둬요."
    return f"main.py 옆에 {top}라는 폴더나 파일이 있는지, 이름이 맞는지 봐요."


if not (HERE / "main.py").exists():
    stop_without_main()

try:
    from fastapi.testclient import TestClient

    from main import app
except Exception as error:
    print("main.py를 불러오지 못했어요. 아래 오류부터 고쳐요.")
    print(f"{type(error).__name__}: {error}")
    if place(error):
        print(f"      볼 곳: {place(error)}")
    if advice(error):
        print(f"      할 일: {advice(error)}")
    sys.exit(1)

client = TestClient(app)

passed = 0


def get(path):
    return send("GET", path)


def post(path, body):
    return send("POST", path, body)


def patch(path, body):
    return send("PATCH", path, body)


def delete(path):
    return send("DELETE", path)


def send(method, path, body=None):
    """요청을 보내고 (상태 코드, 받은 값)을 돌려줘요. 함수 안에서 오류가 나면 500과 오류 한 줄이에요."""
    try:
        res = client.request(method, path, json=body)
    except Exception as error:
        first = str(error).strip().split("\n")[0]
        return 500, f"{type(error).__name__}: {first}"
    try:
        return res.status_code, res.json()
    except ValueError:
        return res.status_code, res.text


warn_files(made=get(FIRST)[0] != 404)


def report(number, title, expected, actual):
    global passed
    if expected == actual:
        passed += 1
        print(f"{number:>2}. 통과  {title}")
        return
    print(f"{number:>2}. 실패  {title}")
    print(f"      나와야 하는 값: {expected}")
    print(f"      실제로 나온 값: {actual}")


def ids(data):
    try:
        return [one["id"] for one in data]
    except (KeyError, TypeError):
        return data


def names(data):
    """목록에 나온 칸 이름을 모두 모아요."""
    try:
        return sorted({name for one in data for name in one.keys()})
    except (AttributeError, TypeError):
        return data


def error_type(data):
    """422 본문에서 type만 꺼내요."""
    try:
        return data["detail"][0]["type"]
    except (KeyError, IndexError, TypeError):
        return data


def challenge(number, cases, before):
    """도전은 하나라도 다르면 아직이에요. before는 도전을 시작하기 전에 첫 요청이 보내는 상태 코드예요."""
    for spot, (title, expected, actual) in enumerate(cases):
        if actual != expected:
            print(f"도전 {number}: 아직")
            if spot == 0 and actual[0] in before:
                return  # 아직 만들지 않았어요
            print(f"      {title}")
            print(f"      나와야 하는 값: {expected}")
            print(f"      실제로 나온 값: {actual}")
            return
    print(f"도전 {number}: 통과")


NEW = {"name": "빨간 장갑", "place": "엘리베이터", "feature": "왼쪽 장갑 안에 이름표가 있어요"}
MISSING = (404, {"detail": "9999번 물건이 없어요"})


def glove(status="keeping"):
    """등록한 물건이 응답에 나오는 모양."""
    return {"id": 6, "name": "빨간 장갑", "place": "엘리베이터", "status": status}


def now(path):
    """바꾼 다음 다시 조회한 상태. 리스트에 정말 저장됐는지 볼 때 써요."""
    code, data = get(path)
    return f"다시 조회하면 {data['status']}" if code == 200 and isinstance(data, dict) and "status" in data else f"다시 조회하면 {code}"


code, data = get("/items")
report(1, "GET /items", (200, [1, 2, 3, 4, 5]), (code, ids(data)))
report(2, "GET /items (보여 줄 칸만 있는지)", (200, ["id", "name", "place", "status"]), (code, names(data)))
second = {"id": 2, "name": "무선 이어폰", "place": "회의실", "status": "keeping"}
report(3, "GET /items/2", (200, second), get("/items/2"))
report(4, "GET /items/9999", MISSING, get("/items/9999"))

report(5, "POST /items", (201, glove()), post("/items", NEW))
report(6, "GET /items/6 (등록됐는지)", (200, glove()), get("/items/6"))
code, data = post("/items", {"name": "빨간 장갑", "place": "엘리베이터"})
report(7, "POST /items (feature를 뺐을 때)", (422, "missing"), (code, error_type(data)))

code, data = patch("/items/6", {"status": "returned"})
report(8, "PATCH /items/6", (200, glove("returned"), "다시 조회하면 returned"), (code, data, now("/items/6")))
code, data = patch("/items/6", {"status": "lost"})
report(9, "PATCH /items/6 (없는 상태)", (422, "enum"), (code, error_type(data)))
report(10, "PATCH /items/9999", MISSING, patch("/items/9999", {"status": "returned"}))

# 도전 2를 풀면 찾아간 물건은 지울 수 없어서, 지우기 전에 보관 중으로 되돌려요
patch("/items/6", {"status": "keeping"})
code, data = delete("/items/6")
left = ids(get("/items")[1])
report(11, "DELETE /items/6", (200, glove(), "남은 번호 [1, 2, 3, 4, 5]"), (code, data, f"남은 번호 {left}"))
report(12, "DELETE /items/9999", MISSING, delete("/items/9999"))

print()
print(f"{COUNT}개 중 {passed}개 통과")

lobby = [
    {"id": 1, "name": "검은색 우산", "place": "로비", "status": "keeping"},
    {"id": 4, "name": "사원증", "place": "로비", "status": "returned"},
]
challenge(
    1,
    [
        ("GET /items/place/로비", (200, lobby), get("/items/place/로비")),
        ("GET /items/place/옥상", (200, []), get("/items/place/옥상")),
    ],
    before=(404, 405, 422),
)

third = {"id": 3, "name": "회색 목도리", "place": "주차장", "status": "returned"}
challenge(
    2,
    [
        ("DELETE /items/3 (이미 찾아간 물건)", (400, {"detail": "이미 찾아간 물건은 지울 수 없어요"}), delete("/items/3")),
        ("GET /items/3", (200, third), get("/items/3")),
    ],
    before=(200, 404, 405),
)
