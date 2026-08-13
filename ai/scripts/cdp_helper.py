#!/usr/bin/env python
"""
CDP Helper — controls the user's live Chrome via remote-debugging-port=9222.
Uses the HTTP /json API + per-page WebSocket (more reliable than browser-level WS).

Usage:
  python cdp_helper.py navigate <url>
  python cdp_helper.py scrape  <url> [wait_seconds]
  python cdp_helper.py list
"""
import sys, json, time, urllib.request
import asyncio, websockets

BASE = "http://localhost:9222"


def _get_json(path):
    with urllib.request.urlopen(BASE + path, timeout=10) as r:
        return json.loads(r.read())


def _put_json(path):
    req = urllib.request.Request(BASE + path, data=b"", method="PUT")
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read())


async def _eval(ws_url, expression):
    async with websockets.connect(ws_url) as ws:
        await ws.send(json.dumps({"id": 1, "method": "Runtime.enable"}))
        await ws.recv()
        await ws.send(json.dumps({"id": 2, "method": "Page.enable"}))
        await ws.recv()
        await ws.send(json.dumps({
            "id": 3, "method": "Runtime.evaluate",
            "params": {"expression": expression, "returnByValue": True, "awaitPromise": True}
        }))
        while True:
            msg = json.loads(await ws.recv())
            if msg.get("id") == 3:
                return msg["result"]["result"].get("value", "")


async def scrape(url, wait=4):
    # create a new tab (PUT verb required by newer Chrome)
    tab = _put_json("/json/new?" + urllib.parse.quote(url, safe=":"))
    ws_url = tab["webSocketDebuggerUrl"]
    time.sleep(wait)
    text = await _eval(ws_url, "document.body.innerText")
    # close the tab
    try:
        _get_json("/json/close/" + tab["id"])
    except Exception:
        pass
    return text


def main():
    if len(sys.argv) < 2:
        print("usage: cdp_helper.py [navigate|scrape|list] <url> [wait]")
        return
    cmd = sys.argv[1]
    if cmd == "list":
        tabs = _get_json("/json")
        for t in tabs:
            print(t.get("id"), t.get("url"), t.get("title"))
    elif cmd == "navigate" and len(sys.argv) > 2:
        tab = _get_json("/json/new?" + urllib.parse.quote(sys.argv[2], safe=":"))
        print("opened:", tab.get("url"))
    elif cmd == "scrape" and len(sys.argv) > 2:
        wait = int(sys.argv[3]) if len(sys.argv) > 3 else 4
        print(asyncio.run(scrape(sys.argv[2], wait))[:9000])
    else:
        print("bad args")


import urllib.parse  # noqa: E402

if __name__ == "__main__":
    main()
