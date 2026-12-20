import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import requests
from bs4 import BeautifulSoup

raw = Path('data/raw')
raw.mkdir(parents=True, exist_ok=True)
manifest = Path('data/raw_manifest.json')
records = json.loads(manifest.read_text()) if manifest.exists() else {}

def fetch(name, url, license_name):
    response = requests.get(url, timeout=100)
    response.raise_for_status()
    content = response.content
    (raw / name).write_bytes(content)
    records[name] = dict(url=url, accessed=str(datetime.now(timezone.utc).date()),
                         license=license_name, sha256=hashlib.sha256(content).hexdigest(),
                         script=__file__.split('/')[-1])
    manifest.write_text(json.dumps(records, indent=2)+'\n')
    return content

repo = 'g-dolphin/WorldCarbonPricingDatabase'
if __name__ == '__main__':
    api='https://api.github.com/repos/'+repo
    meta='Repository metadata [확인 필요]'
    page=fetch('repository.html','https://github.com/'+repo,meta)
    print(BeautifulSoup(page,'html.parser').article.get_text(strip=True)[:500])
    releases=json.loads(fetch('releases.json',api+'/releases',meta))
    tag='v2025.0.0'
    release=next(r for r in releases if r['tag_name']==tag)
    tree=json.loads(fetch('tree.json',api+'/git/trees/'+tag+'?recursive=1',meta))
    assert any('/data/CO2/national/' in x['path'] for x in tree['tree'])
    base='https://raw.githubusercontent.com/'+repo+'/'+tag+'/'
    for name in ['LICENSE','README.md']:
        fetch(name,base+name,meta)
    fetch('wcpd.zip',release['zipball_url'],'LICENSE CC BY-NC-SA 4.0 / README CC BY-NC-ND 4.0 [확인 필요]')
    fetch('owid-co2-codebook.csv','https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-codebook.csv','CC BY 4.0')
    fetch('owid-co2-data.csv','https://owid-public.owid.io/data/co2/owid-co2-data.csv','CC BY 4.0')
