import urllib.request
import json

try:
    url = 'https://pypi.org/pypi/dlib/json'
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())
    
    releases = data['releases']
    print('Latest dlib versions with wheels for Python 3.11 win_amd64:')
    for version in sorted(releases.keys(), reverse=True)[:5]:
        files = releases[version]
        wheels = [f for f in files if 'cp311' in f['filename'] and 'win_amd64' in f['filename']]
        if wheels:
            for w in wheels:
                fname = w['filename']
                url_wheel = w['url']
                print(f'{version}: {fname}')
                print(f'  URL: {url_wheel}')
except Exception as e:
    print(f'Error: {e}')
