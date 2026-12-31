import urllib.request, xml.etree.ElementTree as ET, json, re
from datetime import datetime, timezone
feeds={
"Addis Standard":"https://addisstandard.com/feed/",
"Sudan Tribune":"https://sudantribune.com/feed/",
"France 24":"https://www.france24.com/en/africa/rss",
"TRT World":"https://www.trtworld.com/rss/africa",
"Military Africa":"https://military.africa/feed/",
"Defense Post":"https://thedefensepost.com/feed/",
}
keys=["ethiopia","eritrea","sudan","tplf","rsf","red sea","somalia","djibouti","egypt","assab","tigray"]
items=[]
for source,url in feeds.items():
    try:
        data=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=20).read()
        root=ET.fromstring(data)
        for it in root.findall(".//item")[:30]:
            title=it.findtext("title",""); link=it.findtext("link","")
            desc=re.sub("<.*?>","",it.findtext("description",""))[:280]
            block=["archeolog","archaeolog","egyptolog","ramses","nigeria","malawi","cameroon"]
            if any(k in title.lower() for k in keys) and not any(b in title.lower() for b in block) and sum(1 for x in items if x["source"]==source)<4:
                        items.append({"source":source,"title":title,"link":link,"summary":desc})
    except Exception as e:
        print(source,e)
items=items[:20]
json.dump({"updated":datetime.now(timezone.utc).isoformat(),"items":items},open("news.json","w"),ensure_ascii=False,indent=2)
print(len(items),"stories")
