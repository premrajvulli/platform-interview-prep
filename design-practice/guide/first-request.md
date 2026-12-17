# Day 01 · What happens after a click?

Imagine you sent a friend a short link to a lesson. The short address is https://go.example/abc and the actual page is https://example.org/learn. Assume the mapping already exists. Your job today is only to open the link.

**Pause here.** Write down which computer fetches the lesson. Then predict the outcome for an unknown code.

## High-level design

```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Short link service
    participant D as Link store
    participant P as Lesson website
    B->>S: GET /abc
    S->>D: Look up abc
    alt Code found
        D-->>S: Destination address
        S-->>B: 302 with Location
        B->>P: GET /learn
        P-->>B: Page or destination error
    else Code missing
        D-->>S: No matching row
        S-->>B: 404
    end
```

A browser asks for a page using GET. The short-link service reads a mapping. A 302 response tells the browser to try the address in the Location header. The browser then contacts the other website. With an unknown code, the short-link service returns 404 and the flow stops.

**Interview twist** — The short-link service can return the right address even when the lesson website is down. Track redirect success and final page availability separately. A lookup timeout is a different case too. A service that cannot reach its storage cannot conclude the code is missing.

## Low-level design

Focus on just the lookup. A Python dictionary stores key and value pairs. Here the key is the short code and the value is the address.

```python
links = {"abc": "https://example.org/learn"}

def resolve(code, links):
    return links.get(code)

assert resolve("abc", links) == "https://example.org/learn"
assert resolve("missing", links) is None
```

The function accepts a code and the mapping. The method get returns the stored address when the key exists. It returns None when the key is missing. The web handler then chooses 302 or 404. Run `python3 labs/links.py` from the project root to see both outcomes. This simulates responses without contacting the websites.

## Your change

Add a second code, /docs, pointing to https://example.org/docs in your own file. Predict the output for /DOCS. Write a test for the spelling rule you choose. If you choose case-insensitive matching, consider what happens when someone tries to create both versions.

## A short answer to practise

“I’ll assume the link already exists. For each click I look up the code, return the destination in a redirect and let the browser fetch the page. An unknown code gets a 404. The dictionary demonstrates the rule, but restarting the process would lose newly added entries. For links that must survive restarts I’d use durable storage and make the code unique. I’d measure lookup latency before adding a cache.”

Close the example and explain it differently in your own words. [Optional reference on HTTP 302](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/302)
