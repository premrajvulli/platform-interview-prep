"""A lookup and an HTTP-like response. No server or network involved."""


def resolve(code, links):
    return links.get(code)


def handle_get(code, links):
    destination = resolve(code, links)
    if destination is None:
        return 404, {}
    return 302, {"Location": destination}


if __name__ == "__main__":
    links = {"abc": "https://example.org/learn"}
    for code in ("abc", "missing"):
        print("GET /" + code, handle_get(code, links))
