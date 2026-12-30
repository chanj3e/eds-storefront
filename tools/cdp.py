import os, sys
"""Minimal Chrome DevTools Protocol driver (websocket-client)."""
import json, subprocess, time, urllib.request, os, base64
import websocket

CHROME = 'google-chrome-stable'
PORT = 9222
PROFILE = '/tmp/cdp-profile'

class Chrome:
    def __init__(self, port=PORT):
        self.port = port
        self.proc = subprocess.Popen([
            CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
            '--remote-debugging-port=%d' % port,
            '--user-data-dir=%s' % PROFILE,
            '--window-size=1440,1000', 'about:blank'
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.ws = None
        self.mid = 0
        for _ in range(60):
            try:
                urllib.request.urlopen('http://127.0.0.1:%d/json/version' % port, timeout=1).read()
                break
            except Exception:
                time.sleep(0.25)
        self._connect()

    def _connect(self):
        data = json.loads(urllib.request.urlopen('http://127.0.0.1:%d/json' % self.port, timeout=3).read())
        page = [t for t in data if t.get('type') == 'page'][0]
        self.ws = websocket.create_connection(page['webSocketDebuggerUrl'], timeout=30,
                                             suppress_origin=True)
        self.send('Page.enable')
        self.send('Runtime.enable')

    def send(self, method, params=None):
        self.mid += 1
        mid = self.mid
        self.ws.send(json.dumps({'id': mid, 'method': method, 'params': params or {}}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get('id') == mid:
                if 'error' in msg:
                    raise RuntimeError('%s: %s' % (method, msg['error']))
                return msg.get('result', {})

    def goto(self, url, wait=1.2):
        self.send('Page.navigate', {'url': url})
        time.sleep(wait)

    def ev(self, expr, wait=0.35):
        r = self.send('Runtime.evaluate', {'expression': expr, 'returnByValue': True,
                                           'awaitPromise': True})
        if 'exceptionDetails' in r:
            raise RuntimeError('JS: %s' % json.dumps(r['exceptionDetails'])[:400])
        return r.get('result', {}).get('value')

    def metrics(self, width, height=None, scale=1):
        self.send('Emulation.setDeviceMetricsOverride', {
            'width': width, 'height': height or 900, 'deviceScaleFactor': scale, 'mobile': width < 600})
        time.sleep(0.3)

    def shot(self, path, width=1440, scale=1, full=True):
        self.metrics(width, 900, scale)
        time.sleep(0.4)
        h = 900
        if full:
            size = self.send('Page.getLayoutMetrics')['cssContentSize']
            h = int(size['height'])
        self.send('Emulation.setDeviceMetricsOverride', {
            'width': width, 'height': h, 'deviceScaleFactor': scale, 'mobile': width < 600})
        time.sleep(0.7)
        self.ev("window.scrollTo(0,0)")
        time.sleep(0.2)
        res = self.send('Page.captureScreenshot', {'format': 'png'})
        open(path, 'wb').write(base64.b64decode(res['data']))
        return path, h

    def close(self):
        try:
            self.ws.close()
        except Exception:
            pass
        self.proc.terminate()
        try:
            self.proc.wait(timeout=5)
        except Exception:
            self.proc.kill()
