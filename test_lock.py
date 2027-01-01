"""Run with python test_lock.py after installing Playwright and Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright

def check():
    with sync_playwright() as api:
        browser = api.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(service_workers="block")
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        html = Path(__file__).with_name("index.html").read_bytes()
        page.route("**/*", lambda r: r.fulfill(body=html, content_type="text/html") if r.request.resource_type=="document" else r.abort())
        page.goto("https://localhost/")
        def submit(password, setup=False):
            page.fill('#password', password)
            if setup:
                page.fill('#repeat', password)
            page.click('#unlock')
            page.wait_for_function("!document.querySelector('#unlock').disabled",timeout=5000)
            assert not errors, errors
        assert not page.is_visible('main')
        page.evaluate("""() => {
          const s=defaultState();
          if (!/^[0-9A-F]{32}$/.test(s.roomPin)) throw Error('room key');
          s.roomPin='1234'; s.names[0]='Uji Rahasia';
          localStorage.setItem('gorich-v4',JSON.stringify(s));
          Storage.prototype.setItem=()=>{throw Error('full')};
        }""")
        submit('uji-lokal-123', True)
        assert page.evaluate("!!localStorage.getItem('gorich-v4')") and not page.is_visible('main')
        page.reload()
        submit('uji-lokal-123', True)
        assert page.is_visible('main') and page.evaluate("state.names[0]")=="Uji Rahasia"
        assert page.evaluate("localStorage.length===1 && !JSON.stringify(localStorage).includes('Uji Rahasia')")
        page.evaluate("state.names[0]='Satu'; save(); state.names[0]='Dua'; save();")
        page.wait_for_function("pending===0")
        page.click('[aria-label="Kunci aplikasi"]')
        page.wait_for_selector('#password:visible')
        submit('sandi-salah')
        assert not page.is_visible('main')
        submit('uji-lokal-123')
        assert page.evaluate("state.names[0]==='Dua' && state.roomPin==='1234'")
        assert not errors, errors
        page.evaluate("""() => {
            window.realSave=Storage.prototype.setItem;
            Storage.prototype.setItem=()=>{throw Error('full')};
            state.names[0]='Tertunda'; save();
        }""")
        page.wait_for_selector('#writeError:visible')
        page.click('[aria-label="Kunci aplikasi"]')
        page.wait_for_selector('#password:visible')
        submit('sandi-salah')
        assert not page.is_visible('main')
        submit('uji-lokal-123')
        assert page.evaluate("state.names[0]==='Tertunda'")
        page.evaluate("Storage.prototype.setItem=window.realSave; save();")
        page.wait_for_function("pending===0 && localOk")
        page.reload()
        submit('uji-lokal-123')
        assert page.evaluate("state.names[0]==='Tertunda'")
        browser.close()
        print('PASS: setup, migration rollback, encrypted storage, ordered saves, lock, wrong password and recovery')

if __name__ == "__main__":
    check()

