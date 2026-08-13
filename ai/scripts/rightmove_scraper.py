#!/usr/bin/env python
"""
Rightmove Scraper via user's live Chrome (CDP).
Bypasses bot detection because it uses the real Chrome profile.

Usage:
  python rightmove_scraper.py <rightmove_url> [wait_seconds]
  python rightmove_scraper.py "https://www.rightmove.co.uk/properties-....html" 8

Outputs: extracted text to stdout (pipe to file or parse).
"""
import sys, json, time, urllib.request, urllib.parse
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


async def scrape(url, wait=8):
    tab = _put_json("/json/new?" + urllib.parse.quote(url, safe=":"))
    ws_url = tab["webSocketDebuggerUrl"]
    time.sleep(wait)
    # Extract structured data: price, address, beds, agent, auction flag
    expr = """
    (function(){
      var txt = document.body.innerText;
      var price = (txt.match(/£[\\d,]+/)||[''])[0];
      var auction = /auction|modern method|conditional/i.test(txt);
      return JSON.stringify({price: price, auction: auction, text: txt.slice(0, 8000)});
    })()
    """
    out = await _eval(ws_url, expr)
    try:
        _get_json("/json/close/" + tab["id"])
    except Exception:
        pass
    return out


def main():
    if len(sys.argv) < 2:
        print("usage: rightmove_scraper.py <url> [wait]")
        return
    wait = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    print(asyncio.run(scrape(sys.argv[2], wait)))


if __name__ == "__main__":
    main()
