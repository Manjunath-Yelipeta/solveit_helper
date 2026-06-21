from fastcore.utils import *
from base64 import b64decode
from httpx import post
from IPython.display import Image
from ipykernel_helper import get_md
from dialoghelper import *
def fetch_page(
    url:str, # URL to fetch
    browserHtml:bool=True, # Use a browser to render js page?
    as_md:bool=False, # Convert HTML to markdown?
    screenshot:bool=False, # Also return a screenshot?
    timeout:float=120 # httpx timeout in seconds
):
    "Fetch a page"
    data = dict(url=url, browserHtml=browserHtml, screenshot=screenshot)
    r = post("https://api.zyte.com/v1/extract", auth=(apikey, ""), json=data, timeout=timeout)
    r.raise_for_status()
    rj = r.json()
    if rj['statusCode'] != 200: raise Exception(f"Status {rj['statusCode']} for {url}")
    html = get_md(rj['browserHtml']) if as_md else rj['browserHtml']
    img = Image(data=b64decode(rj['screenshot'])) if screenshot and 'screenshot' in rj else None
    return (html, img) if screenshot else html
def gcloud_doc(url:str):
    "Fetch markdown content from a Google Cloud documentation page"
    html = fetch_page(url)
    soup = BeautifulSoup(html, 'html.parser')
    content = soup.select_one('.devsite-article-body')
    return get_md(str(content)) if content else None
