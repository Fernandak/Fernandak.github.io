"""Real Chrome checks using WebDriver and Python standard library only."""
import json
import os
from pathlib import Path
import subprocess
import time
import urllib.request
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "http://127.0.0.1:8765"
DRIVER = "http://127.0.0.1:9515"
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
PAGES = ["/"] + [n.text.removeprefix("https://fernandak.github.io") for n in ET.parse(ROOT/"sitemap.xml").findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
assert len(PAGES)==13
def api(path, data=None, method=None):
    req = urllib.request.Request(DRIVER+path, data=None if data is None else json.dumps(data).encode(), headers={"Content-Type":"application/json"}, method=method)
    with opener.open(req, timeout=30) as response:
        return json.load(response)["value"]
def ready(url):
    for _ in range(100):
        try:
            with opener.open(url,timeout=2) as response:
                if response.status==200: return
        except OSError: pass
        time.sleep(.2)
    raise RuntimeError("Local endpoint unavailable: "+url)
driver=subprocess.Popen(["chromedriver","--port=9515","--allowed-ips=127.0.0.1"], stdout=subprocess.DEVNULL,stderr=subprocess.STDOUT)
session=None
try:
    ready(DRIVER+"/status")
    session=api("/session",{"capabilities":{"alwaysMatch":{"browserName":"chrome","goog:chromeOptions":{"args":["--headless","--no-sandbox","--disable-dev-shm-usage","--no-first-run","--disable-background-networking","--force-prefers-reduced-motion"]}}}})["sessionId"]
    prefix="/session/"+session
    def js(script,*args):
        return api(prefix+"/execute/sync",{"script":script,"args":args})
    def nav(path):
        api(prefix+"/url",{"url":BASE+path})
        assert js("return document.readyState")=="complete"
    def keys(value):
        api(prefix+"/actions",{"actions":[{"type":"key","id":"keyboard","actions":[{"type":"keyDown","value":value},{"type":"keyUp","value":value}]}]})
        api(prefix+"/actions",method="DELETE")
    for width,height in [(390,844),(1440,900)]:
        api(prefix+"/window/rect",{"width":width,"height":height})
        for path in PAGES:
            nav(path)
            stats=js("return {width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,main:document.querySelectorAll('main').length,h1:document.querySelectorAll('h1').length,broken:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length}")
            assert stats["width"]<=width+1 and stats["width"]>=width-20, (path,width,stats)
            assert stats["scroll"]<=stats["width"]+1 and stats["main"]==stats["h1"]==1 and stats["broken"]==0,(path,width,stats)
            keys("\ue004")
            assert js("return document.activeElement.classList.contains('skip')"),(path,width,"first keyboard focus")
            keys("\ue007")
            assert js("return location.hash")== "#main",(path,width,"skip link")
            print("PASS browser",width,path,flush=True)
    for path,other,expected in [("/pt-br/","/en/","Engenharia de Software"),("/en/","/pt-br/","Software Engineering")]:
        nav(path)
        before=js("return document.documentElement.dataset.theme || (matchMedia('(prefers-color-scheme:light)').matches?'light':'dark')")
        js("document.getElementById('theme').click()")
        after=js("return document.documentElement.dataset.theme")
        assert after in ("light","dark") and after!=before
        nav(path)
        assert js("return document.documentElement.dataset.theme")==after
        js("document.getElementById('terminal-input').focus()")
        for char in "whoami": keys(char)
        keys("\ue007")
        assert expected in js("return document.getElementById('terminal-output').textContent")
        payload="<img src=x onerror=alert(1)>"
        js("document.getElementById('terminal-input').value=arguments[0];document.getElementById('terminal-form').requestSubmit()",payload)
        assert js("return document.getElementById('terminal-output').textContent.includes(arguments[0])",payload)
        assert js("return document.getElementById('terminal-output').querySelectorAll('img').length")==0
        js("document.getElementById('terminal-input').value='clear';document.getElementById('terminal-form').requestSubmit()")
        assert js("return document.getElementById('terminal-output').textContent")==""
        js("document.querySelector('[data-language][href='+JSON.stringify(arguments[0])+']').click()",other)
        for _ in range(50):
            if js("return location.pathname")==other: break
            time.sleep(.1)
        assert js("return location.pathname")==other
        print("PASS theme persistence, language, keyboard terminal and text-only input",path,flush=True)
finally:
    if session:
        try: api("/session/"+session,method="DELETE")
        except OSError: pass
    driver.terminate()
    try: driver.wait(timeout=10)
    except subprocess.TimeoutExpired:
        driver.kill()
        driver.wait()
