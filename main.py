from bs4 import BeautifulSoup

xml_doc = open("comp-ai(1)").read()

soup = BeautifulSoup(xml_doc, 'lxml-xml')


entries = soup.find_all("entry")
for i, e in enumerate(entries, 1):

    title = e.find("title").get_text(strip=True) if e.find("title") else ""

    link_tag = e.find("link", rel="alternate") or e.find("link")
    href = link_tag.get("href") if link_tag else ""

    summary_tag = e.find("summary")
    text = summary_tag.get_text(" ", strip=True) if summary_tag else ""

    print(f"{i}")
    print("Title:", title)
    print("Href:", href)
    if text:
        print("Text:", text)
