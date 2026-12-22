"""Build the public reader copy with a current daily calendar and local portraits."""
from datetime import datetime,date,timedelta
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import shutil,sys
from urllib.parse import urlparse,unquote
from pyluach import dates
sys.path.insert(0,str(Path(__file__).resolve().parent))
import daf_calendar as calendar
from portraits import Document
from chavruta import add_links, published_sheets, write_revisions
from kollel_pages import add_kollel
from learn_pages import add_learning
from lehrhaus.bartenura import export as export_bartenura
from lehrhaus.tamid_bartenura import export as export_tamid_bartenura
from lehrhaus.korban_haedah import export as export_korban_haedah
from lehrhaus.penei_moshe import export as export_penei_moshe
from lehrhaus.rashi import export as export_rashi
from zoneinfo import ZoneInfo
ROOT=Path(__file__).resolve().parents[1]
READER_BYTE_LIMIT=900_000_000  # Keep 100 MB below the GitHub Pages 1 GB published site limit.
PUBLIC={'index.html','404.html','robots.txt','sitemap.xml','.nojekyll','about/index.html','sources/index.html','tractates/index.html'}
PUBLIC|={'assets/'+n for n in ['site.css','site.js','sources.css','source-library.js','sefaria-navigation.js','mark.svg','daf.css','daf.js','portraits.css']}
PUBLIC|={'data/'+n for n in ['calendar.json','catalogue.json','source-provenance.json','sefaria-library.json','daf-calendar.json']}

def bi(en,he):
    return '<span class="l-en" lang="en" dir="ltr">'+escape(en)+'</span><span class="l-he" lang="he" dir="rtl">'+escape(he)+'</span>'

def check_input(source):
    import re
    if sum(p.stat().st_size for p in source.rglob('*') if p.is_file())>READER_BYTE_LIMIT:raise ValueError('Reader source exceeds limit')
    for p in source.rglob('*'):
        if p.is_symlink():raise ValueError('No symbolic reader assets')
        if not p.is_file():continue
        name=p.relative_to(source).as_posix()
        if name not in PUBLIC and not re.fullmatch(r'shiur/[a-z0-9]+(?:-[a-z0-9]+)*/(?:sources/)?index.html',name):raise ValueError('Unknown public asset: '+name)
    for e in json.loads((source/'data/catalogue.json').read_text())['editions']:
        if set(e)!={'id','title','parashah','target_shabbat','category'}:raise ValueError('Unknown reader catalogue fields')

def refresh_tractates(index, today):
    """Keep displayed ranges, cycle labels, order and destinations in agreement."""
    doc = Document(index)
    entries = calendar.reader_tractates(today)
    cards = [node for node in doc.nodes if node.has('tractate-card')]
    by_id = {card.attrs['data-tractate']: card for card in cards}
    if len(cards) != len(entries) or set(by_id) != {entry['id'] for entry in entries}:
        raise ValueError('Tractate overview must contain every tractate exactly once')
    rendered = []
    for entry in entries:
        card = by_id[entry['id']]
        markup = index[card.start:card.end]
        changes = []
        for child in doc.nodes:
            if not card.opening_end <= child.start < card.closing_start:
                continue
            if child.has('eyebrow'):
                value = entry['start']+' — '+entry['end']+' · '+bi('Cycle '+str(entry['cycle']), 'מחזור '+str(entry['cycle']))
                changes.append((child.opening_end-card.start, child.closing_start-card.start, value))
            if child.tag == 'a':
                opening = index[child.start:child.opening_end]
                opening = opening.replace(escape(child.attrs['href'], quote=True), '../?date='+entry['start']+'#calendar')
                changes.append((child.start-card.start, child.opening_end-card.start, opening))
        for start, end, value in sorted(changes, reverse=True):
            markup = markup[:start]+value+markup[end:]
        rendered.append(markup)
    grid = next(node for node in doc.nodes if node.has('tractate-grid'))
    main = next(node for node in doc.nodes if node.has('tractates-main'))
    intro = next(node for node in doc.nodes if node.tag == 'p' and main.opening_end <= node.start < grid.start)
    cycles = sorted({entry['cycle'] for entry in entries})
    cycle_label = str(cycles[0]) if len(cycles) == 1 else str(cycles[0])+'–'+str(cycles[-1])
    span = entries[0]['start']+' — '+entries[-1]['end']
    en = 'Current and upcoming tractates · '+('Cycle ' if len(cycles) == 1 else 'Cycles ')+cycle_label+' · '+span
    he = 'המסכת הנלמדת והמסכתות הבאות · '+('מחזור ' if len(cycles) == 1 else 'מחזורים ')+cycle_label+' · '+span
    changes = [(grid.opening_end, grid.closing_start, ''.join(rendered)),
               (intro.opening_end, intro.closing_start, bi(en, he))]
    for start, end, value in sorted(changes, reverse=True):
        index = index[:start]+value+index[end:]
    return index


def build(source,output,now=None, *, sheets=()):
    check_input(source)
    if output.exists():raise ValueError('Output already exists')
    shutil.copytree(source,output)
    shutil.copytree(ROOT/'reader/portraits',output/'assets/portraits')
    shutil.copyfile(ROOT/'reader/rabbis.json',output/'assets/rabbis.json')
    now=now or datetime.now(ZoneInfo('Asia/Jerusalem'));today=now.astimezone(ZoneInfo('Asia/Jerusalem')).date();row=calendar.learning_day(today)
    (output/'data/daf-calendar.json').write_text(json.dumps(calendar.reader_calendar(today),ensure_ascii=False,indent=2)+'\n')
    profiles=json.loads((ROOT/'reader/rabbis.json').read_text())['profiles']
    profile=profiles[((row['cycle']-14)*2711+row['day_in_cycle']-1)%len(profiles)]
    for p in profiles:
        f=output/p['image']
        if sha256(f.read_bytes()).hexdigest()!=p['image_sha256']:raise ValueError('Portrait checksum mismatch')
    home=(output/'index.html').read_text();doc=Document(home);edits=[]
    values={'today-daf':bi(row['label']['en'],row['label']['he']),'today-cycle':bi('Cycle '+str(row['cycle']),'מחזור '+str(row['cycle'])),'today-date':bi(today.strftime('%d %B %Y'),dates.GregorianDate.from_pydate(today).to_heb().hebrew_date_string())}
    feature=next(n for n in doc.nodes if n.has('daily-feature'))
    for node in doc.nodes:
        if node.attrs.get('id') in values:edits.append((node.opening_end,node.closing_start,values[node.attrs['id']]))
        if 'data-daf-source' in node.attrs:
            opening=home[node.start:node.opening_end];old=node.attrs['href'];url=row['source_links'][int(node.attrs['data-daf-source'])]
            edits.append((node.start,node.opening_end,opening.replace('href="'+escape(old,quote=True)+'"','href="'+escape(url,quote=True)+'?lang=bi"' if '?' not in url else 'href="'+escape(url,quote=True)+'"')))
        if feature.opening_end<=node.start<feature.closing_start and 'data-rabbi-portrait' in node.attrs:
            old=node.attrs['data-rabbi-portrait'];markup=home[node.start:node.end]
            original=next(p for p in profiles if p['id']==old)
            markup=markup.replace(old,profile['id']).replace(escape(original['name'],quote=True),escape(profile['name'],quote=True))
            edits.append((node.start,node.end,markup))
    # A server-rendered current study link is never borrowed from a previous date.
    node=next(n for n in doc.nodes if n.attrs.get('id')=='today-lesson')
    study=next((e for e in json.loads((output/'data/catalogue.json').read_text())['editions'] if e['id']==row['id']),None)
    markup='<a class="button primary" id="today-lesson"'+(' href="./shiur/'+study['id']+'/">'+bi('Read today’s study →','לשיעור של היום ←') if study else ' hidden>')+'</a>'
    edits.append((node.start,node.end,markup))
    for start,end,markup in sorted(edits,reverse=True):home=home[:start]+markup+home[end:]
    (output/'index.html').write_text(home)
    # The tractate overview must advance even while no new study guide is published.
    index_path=output/'tractates/index.html'
    index_path.write_text(refresh_tractates(index_path.read_text(), today))
    editions=json.loads((output/"data/catalogue.json").read_text())["editions"]
    # Kollel Iyun Hadaf aids come only from the committed cache (reader/kollel/data); the build never fetches them.
    enriched=add_kollel(output, editions)
    add_links(output, editions, sheets)
    # Guided learning reads only reader/talmud/data (committed); the button appears only where its data exists.
    learning=add_learning(output, editions)
    # Rashi in English as public downloads (downloads/rashi/), from the committed translation files only.
    rashi_downloads=export_rashi(output)
    # Penei Moshe on Yerushalmi Shekalim in English (downloads/penei-moshe/), likewise.
    penei_moshe_downloads=export_penei_moshe(output)
    korban_haedah_downloads=export_korban_haedah(output)
    bartenura_downloads=export_bartenura(output)
    bartenura_downloads+=export_tamid_bartenura(output)
    write_revisions(output, editions)
    yerushalmi_pages, yerushalmi_downloads = build_yerushalmi(output)
    return {'date':today.isoformat(),'daf':row['label']['en'],'cycle':row['cycle'],'portraits':len(profiles),'public_files':sum(p.is_file() for p in output.rglob('*')),'kollel_pages':enriched,'learn_pages':learning,'rashi_downloads':rashi_downloads,'penei_moshe_downloads':penei_moshe_downloads,'bartenura_downloads':bartenura_downloads,'korban_haedah_downloads':korban_haedah_downloads,'yerushalmi_downloads':yerushalmi_downloads,'yerushalmi_pages':yerushalmi_pages}

def build_yerushalmi(output):
    """Include the optional reader and its navigation together, or validate the original site alone."""
    pages = None
    script = output / "assets/site.js"
    original = script.read_bytes()
    try:
        import yerushalmi_pages as pages
        from lehrhaus.yerushalmi import export
        downloads = export(output)
        count = pages.add_yerushalmi(output)
        if not count or not (output / "yerushalmi/index.html").is_file():
            raise ValueError("no Yerushalmi index")
        navigation = (pages.ASSET_DIR / "navigation.js").read_bytes()
        if pages.size(output) + len(navigation) + 1 > READER_BYTE_LIMIT - 5_000_000:
            raise ValueError("the site would come within 5 MB of READER_BYTE_LIMIT")
        # No edits to the source site or to existing HTML. Include the link only for successful builds.
        script.write_bytes(original + b"\n" + navigation)
        validate(output)
        return count, downloads
    except Exception as error:
        if pages is not None:
            pages.remove(output)
        if script.read_bytes() != original:
            script.write_bytes(original)
        print("::warning title=Yerushalmi pages skipped::" + type(error).__name__ + ": " + str(error), file=sys.stderr)
        validate(output)  # Fail on real problems with the original reader.
        return 0, 0


def validate(output):
    for page in output.rglob('*.html'):
        doc=Document(page.read_text());ids=[n.attrs['id'] for n in doc.nodes if 'id' in n.attrs]
        if len(ids)!=len(set(ids)):raise ValueError('Duplicate HTML IDs')
        for node in doc.nodes:
            for attr in ['href','src']:
                value=node.attrs.get(attr,'');url=urlparse(value)
                if not value or url.scheme or url.netloc or not url.path:continue
                path=(page.parent/unquote(url.path)).resolve()
                if not path.is_relative_to(output.resolve()):raise ValueError('Escaping reader asset')
                if not path.is_file() and not (path/'index.html').is_file():raise ValueError('Missing reader asset: '+str(path))
    if sum(p.stat().st_size for p in output.rglob('*') if p.is_file())>READER_BYTE_LIMIT:raise ValueError('Reader size exceeds limit')

if __name__=='__main__':print(json.dumps(build(ROOT/'site',ROOT/'_site',sheets=published_sheets()),ensure_ascii=False))
