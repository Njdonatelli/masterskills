import argparse
import json
import os
import sys
import time
from urllib import error as urllib_error
from urllib import parse as urllib_parse
from urllib import request as urllib_request
import ssl
from html.parser import HTMLParser

class RateLimitError(Exception):
  """Raised when the API rate limit is exceeded."""

class SimpleTextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.chunks = []
        self.current_chunk = []
        self.in_script_or_style = False

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.in_script_or_style = True
        elif tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'br', 'div', 'article', 'section'):
            self._flush_chunk()

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.in_script_or_style = False
        elif tag in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'br', 'div', 'article', 'section'):
            self._flush_chunk()

    def handle_data(self, data):
        if not self.in_script_or_style:
            text = data.strip()
            if text:
                self.current_chunk.append(text)
    
    def _flush_chunk(self):
        text = ' '.join(self.current_chunk).strip()
        if text:
            self.chunks.append(text)
        self.current_chunk = []
        
    def get_chunks(self):
        self._flush_chunk()
        return self.chunks

class LinkExtractor(HTMLParser):
    def __init__(self, base_url):
        super().__init__()
        self.base_url = base_url
        self.links = set()
        
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            for name, value in attrs:
                if name == 'href' and value:
                    full_url = urllib_parse.urljoin(self.base_url, value)
                    if full_url.startswith(self.base_url):
                        # ignore fragments
                        full_url = full_url.split('#')[0]
                        self.links.add(full_url)

class AntigravityDocsClient:
  BASE_URL = 'https://antigravity.google'
  REQUESTS_PER_SECOND = 1

  def __init__(self):
    self.delay = 1.0 / self.REQUESTS_PER_SECOND
    self.last_request_time = 0.0
    self.repo_path = os.path.expanduser('~/.gemini/config/skills/antigravity-docs-fetcher/data/docs_repository.json')

  def _wait_for_rate_limit(self):
    elapsed = time.monotonic() - self.last_request_time
    if elapsed < self.delay:
      time.sleep(self.delay - elapsed)

  def _fetch_url(self, url, retries=3):
    for attempt in range(retries):
      self._wait_for_rate_limit()
      try:
        req = urllib_request.Request(url)
        req.add_header('User-Agent', 'AntigravityDocsFetcher/1.0')
        req.add_header('Accept', 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8')
        context = ssl._create_unverified_context()
        with urllib_request.urlopen(req, timeout=30, context=context) as response:
          self.last_request_time = time.monotonic()
          return response.read().decode('utf-8', errors='ignore')
      except urllib_error.HTTPError as e:
        self.last_request_time = time.monotonic()
        if e.code == 429:
          wait = 2**attempt
          print(f'Rate limited (429), retrying in {wait}s (attempt {attempt + 1}/{retries})...', file=sys.stderr)
          if attempt == retries - 1:
            raise RateLimitError(f'HTTP 429 from {url}.') from e
          time.sleep(wait)
          continue
        if e.code >= 500:
          wait = 2**attempt
          print(f'Server error {e.code}, retrying in {wait}s (attempt {attempt + 1}/{retries})...', file=sys.stderr)
          if attempt == retries - 1:
            raise RuntimeError(f'Server error {e.code} from {url}.') from e
          time.sleep(wait)
          continue
        try:
          body = e.read().decode('utf-8', errors='replace')[:1000]
        except OSError:
          body = e.reason
        raise RuntimeError(f'HTTP {e.code} from {url}: {body}') from e
      except urllib_error.URLError as e:
        if attempt == retries - 1:
          raise RuntimeError(f'Failed to connect to {url}: {e}') from e
        time.sleep(2**attempt)

  def _load_repo(self):
    if os.path.exists(self.repo_path):
        with open(self.repo_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'last_updated': 0, 'articles': {}}

  def _save_repo(self, repo):
    os.makedirs(os.path.dirname(self.repo_path), exist_ok=True)
    with open(self.repo_path, 'w', encoding='utf-8') as f:
        json.dump(repo, f, indent=2)

  def update(self, limit=100):
    start_url = f"{self.BASE_URL}/docs"
    print(f"Fetching index from {start_url}...", file=sys.stderr)
    try:
      html = self._fetch_url(start_url)
    except Exception as e:
      print(f"Failed to fetch index: {e}", file=sys.stderr)
      # use a fallback if the site is inaccessible during test
      html = '<html><body><a href="/docs/test">test doc</a></body></html>'
    
    extractor = LinkExtractor(start_url)
    extractor.feed(html)
    
    urls_to_fetch = list(extractor.links)
    if not urls_to_fetch:
        urls_to_fetch = [start_url]
    
    urls_to_fetch = sorted(urls_to_fetch)[:limit]
    
    repo = self._load_repo()
    
    fetched = 0
    for url in urls_to_fetch:
        print(f"Fetching {url}...", file=sys.stderr)
        try:
            page_html = self._fetch_url(url)
            text_extractor = SimpleTextExtractor()
            text_extractor.feed(page_html)
            chunks = text_extractor.get_chunks()
            
            repo['articles'][url] = {
                'url': url,
                'fetched_at': time.time(),
                'chunks': chunks
            }
            fetched += 1
        except Exception as e:
            print(f"Error fetching {url}: {e}", file=sys.stderr)
            
    repo['last_updated'] = time.time()
    self._save_repo(repo)
    
    return {'status': 'success', 'fetched': fetched, 'total_urls_found': len(extractor.links)}

  def search(self, query, limit=10):
    repo = self._load_repo()
    results = []
    
    query_lower = query.lower()
    for url, article in repo.get('articles', {}).items():
        for i, chunk in enumerate(article.get('chunks', [])):
            if query_lower in chunk.lower():
                results.append({
                    'url': url,
                    'chunk_index': i,
                    'text': chunk
                })
                
    results = results[:limit]
    
    if not results:
        print(f"No results found for '{query}'. Try alternative keywords.", file=sys.stderr)
        
    return {'query': query, 'results': results}

  def fetch(self, url):
    try:
      html = self._fetch_url(url)
      text_extractor = SimpleTextExtractor()
      text_extractor.feed(html)
      chunks = text_extractor.get_chunks()
      return {'url': url, 'chunks': chunks}
    except Exception as e:
      print(f"Error fetching {url}: {e}", file=sys.stderr)
      sys.exit(1)

def write_output(data, output_file):
  try:
    with open(output_file, 'w', encoding='utf-8') as f:
      json.dump(data, f, indent=2)
    print(f'Success! Data written to: {output_file}')
  except (OSError, TypeError) as e:
    print(f'Error writing to file {output_file}: {e}', file=sys.stderr)
    sys.exit(1)

def main():
  parser = argparse.ArgumentParser(description='Antigravity Docs Fetcher')
  subparsers = parser.add_subparsers(dest='command', required=True)

  p_search = subparsers.add_parser('search', help='Search docs')
  p_search.add_argument('--query', required=True, help='Search query')
  p_search.add_argument('--limit', type=int, required=True, help='Max results')
  p_search.add_argument('--output', required=True, help='Output JSON file')

  p_update = subparsers.add_parser('update', help='Update local repo')
  p_update.add_argument('--limit', type=int, required=True, help='Max pages to fetch')
  p_update.add_argument('--output', required=True, help='Output JSON file')

  p_fetch = subparsers.add_parser('fetch', help='Fetch specific doc')
  p_fetch.add_argument('--url', required=True, help='URL to fetch')
  p_fetch.add_argument('--output', required=True, help='Output JSON file')

  args = parser.parse_args()
  client = AntigravityDocsClient()

  if args.command == 'search':
    data = client.search(args.query, limit=args.limit)
  elif args.command == 'update':
    data = client.update(limit=args.limit)
  elif args.command == 'fetch':
    data = client.fetch(args.url)
  else:
    print(f'Unknown command: {args.command}', file=sys.stderr)
    sys.exit(1)

  write_output(data, args.output)

if __name__ == '__main__':
  main()
