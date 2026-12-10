from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=browser.new_page(offline=True,viewport={'width':1440,'height':900}); errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((root/'examples/procure-to-pay-v29/yaml/ontology-graph.html').as_uri()); page.locator('#chart canvas').first.wait_for()
 page.locator('#search').fill('QR-RECON'); page.locator('.sr-item').first.wait_for(); assert page.locator('.sr-item').count()==1
 page.locator('.sr-item').first.click(); page.wait_for_timeout(500)
 assert not errors,errors
 print('Offline Chromium: canvas, exact ID search, result click; no page errors')
 browser.close()
