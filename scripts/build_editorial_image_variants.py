#!/usr/bin/env python3
"""Deterministic crop/resize/encode of selected editorial art; no image synthesis."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image, ImageOps
import yaml

class Quoted(str):
    """Keep locale-formatted figures strings in Ruby/Psych as well as PyYAML."""

yaml.SafeDumper.add_representer(Quoted, lambda dumper, value: dumper.represent_scalar('tag:yaml.org,2002:str', value, style='"'))

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'docs/plans/20260912-heroes-casen/evidence/images'
VARIANTS = {
    'hero': (1600, 900, 250000, 'hero'),
    'hero-mobile': (800, 450, 100000, 'hero'),
    'teaser': (1280, 720, 180000, 'teaser'),
    'teaser-mobile': (640, 360, 70000, 'teaser'),
    'og': (1200, 630, 180000, 'og'),
}
TOOL_PROVENANCE = {
    'ImageGen de OpenAI mediante Codex': ('OpenAI', 'Codex'),
    'Image Generator de Google mediante Antigravity': ('Google', 'Antigravity'),
    'ImageGen mediante Antigravity': ('Google', 'Antigravity'),  # historical label
}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def parse_centering(value, default=(0.65, 0.5)):
    if value is None:
        return default
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ValueError(f'Invalid og_centering: expected [cx, cy], got {value!r}')
    cx, cy = value
    if not (isinstance(cx, (int, float)) and isinstance(cy, (int, float))):
        raise ValueError(f'Invalid og_centering coordinates: {value!r}')
    if not (0.0 <= float(cx) <= 1.0 and 0.0 <= float(cy) <= 1.0):
        raise ValueError(f'og_centering out of [0.0, 1.0] range: {value!r}')
    return (float(cx), float(cy))

def encode(source, output, size, budget, compact, centering=(0.65, 0.5)):
    frame = source
    if compact:
        width, height = frame.size
        frame = frame.crop((round(width*.08), round(height*.04), width, round(height*.96)))
    frame = ImageOps.fit(frame, size, method=Image.Resampling.LANCZOS, centering=centering)
    for quality in (88,84,80,76,72):
        frame.save(output, 'WEBP', quality=quality, method=6, exact=True)
        if output.stat().st_size <= budget:
            return quality
    raise ValueError(f'Image quality/weight conflict: {output}; do not silently overcompress')

def source_provenance(item, strict):
    tool = item.get('tool')
    provider = item.get('provider')
    interface = item.get('interface')
    if strict and (not tool or not provider or not interface):
        raise ValueError('New editorial batches require tool, provider and interface')
    if not tool:
        return {}
    expected = TOOL_PROVENANCE.get(tool)
    if expected is None:
        raise ValueError(f'Unknown editorial image tool: {tool}')
    if provider is not None and provider != expected[0]:
        raise ValueError(f'Provider contradicts tool: {provider} / {tool}')
    if interface is not None and interface != expected[1]:
        raise ValueError(f'Interface contradicts tool: {interface} / {tool}')
    result = {'tool': tool, 'provider': expected[0], 'interface': expected[1]}
    if item.get('model'):
        result['model'] = item['model']
    return result

def sufficient_native_resolution(image):
    width, height = image.size
    return min(width, height * 16 / 9) >= 1600 and min(height, width * 9 / 16) >= 900

def build(selection, evidence=EVIDENCE):
    inventory=json.loads((evidence.parent/'inventory.json').read_text())
    strict=evidence.resolve()!=EVIDENCE.resolve()
    public=[]
    for ref, item in selection.items():
        posts=[p['file'] for p in inventory if p['ref']==ref]
        if not posts:
            raise ValueError(f'Expected at least one post for {ref}')
        source=Path(item['source'])
        if not source.is_absolute():
            source=ROOT/source
        if not source.is_file():
            raise FileNotFoundError(source)
        provenance=source_provenance(item,strict)
        og_centering=parse_centering(item.get('og_centering'))
        image=ImageOps.exif_transpose(Image.open(source)).convert('RGB')
        if strict and not sufficient_native_resolution(image):
            raise ValueError(f'Native source is too small for a 1600x900 hero: {source} {image.size}')
        master=evidence/'sources'/(ref+source.suffix)
        master.parent.mkdir(parents=True,exist_ok=True)
        if master.exists() and digest(master)!=digest(source):
            raise ValueError('An immutable master already exists with different content')
        if not master.exists():
            shutil.copyfile(source,master)
        destination=ROOT/'assets/images/heroes-v2'/ref
        destination.mkdir(parents=True,exist_ok=True)
        visual_id=item['visual_id']
        catalog_path=ROOT/'_data/visuales'/(visual_id+'.yml')
        catalog=yaml.safe_load(catalog_path.read_text()) if catalog_path.exists() else {'slug':visual_id,'ref':ref,'piezas':[]}
        catalog['ref']=ref
        published=[post for post in posts if post.startswith('_posts/')]
        drafts=[post for post in posts if post.startswith('_drafts/')]
        if published:
            catalog['posts']=published
        else:
            catalog.pop('posts',None)
        if drafts:
            catalog['drafts']=drafts
        else:
            catalog.pop('drafts',None)
        existing_pieces = catalog.get('piezas', [])
        replacements = {}
        for piece in catalog['piezas']:
            if 'cifras' in piece:
                piece['cifras'] = [Quoted(str(value)) for value in piece['cifras']]
        paths={}
        for name,(width,height,budget,role) in VARIANTS.items():
            file=destination/f'{name}-{width}x{height}.webp'
            centering=og_centering if name=='og' else (0.65, 0.5)
            quality=encode(image,file,(width,height),budget,name in ('teaser','teaser-mobile','og'),centering=centering)
            relative=file.relative_to(ROOT).as_posix()
            piece={'id':'editorial-v2-'+name,'rol':role,'archivo':relative,'estado':'publicable',
                   'origen':'ia-integrada' if item['ai_generated'] else 'procedencia-no-documentada',
                   'ancho':width,'alto':height,'bytes':file.stat().st_size,'sha256':digest(file),
                   'alt':item['alt'],
                   'provenance':{'status':item['provenance_status'],'source_sha256':digest(master),
                                 'note':item['note'],'encoding':f'WebP quality={quality}; Lanczos; deterministic derivative'}}
            piece['provenance'].update(provenance)
            replacements[piece['id']] = piece
            paths[name]='/'+relative
        catalog['piezas'] = [replacements.pop(piece['id'], piece) for piece in existing_pieces]
        catalog['piezas'].extend(replacements.values())
        catalog_path.write_text(yaml.safe_dump(catalog,allow_unicode=True,sort_keys=False,width=110))
        public.append({'ref':ref,'visual_id':visual_id,'paths':paths,'ai_generated':item['ai_generated'],'alt':item['alt']})
    (evidence/'derivatives.json').write_text(json.dumps(public,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'families':len(public),'derivatives':len(public)*len(VARIANTS)},ensure_ascii=False))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--evidence-dir',type=Path,default=EVIDENCE)
    parser.add_argument('--selection',type=Path)
    args=parser.parse_args()
    evidence=args.evidence_dir.resolve()
    selection=(args.selection or evidence/'selected-sources.json').resolve()
    build(json.loads(selection.read_text()), evidence=evidence)
