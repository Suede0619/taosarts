"""Build the owner-facing presentation and its matching slide script."""
from io import BytesIO
import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

BASE = Path(__file__).resolve().parents[1]
EDITIONS = BASE / 'decks/owner-editions'
MEDIA = BASE / 'private/owner-2026-11-19/layout'
ID = '01-Owner-and-Venue'
WIDTH, HEIGHT = 13 + 1 / 3, 7.5
PAPER, INK, GREEN = 'F6F3EA', '18312E', '193A35'
MUTED, RULE, MINT = '52635C', 'B9C1B6', 'C3DACC'
SERIF, SANS = 'Baskerville', 'Helvetica Neue'
CREDIT = 'Photography courtesy Denver Art Museum.'
HOME = 'https://www.denverenergycenter.com/home'
ART = 'https://www.denverartmuseum.org/en/object/'
CITY = 'https://denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/'
NOTES = {
    'owner_cover': f'Illustrative AI edit of a Denver Energy Center lobby photograph. Albert Bierstadt, Wind River Country, Denver Art Museum 1987.47, open access. {CREDIT} The reference illustrates placement. No museum loan, artist participation or sale is proposed. {HOME} {ART}1987.47',
    'owner_terms': 'Any negotiated rate would replace the historical event-profit illustration for this proposal. First fund the obligation from organizer resources, model downside and document eligible invoices, returns and timing with the sellers and owner. No rate or minimum payment has been authorized.',
    'owner_exposure': 'The preview, invitation and follow-up are proposed organizer deliverables. Attendance, leases and press coverage are unknown. Photograph from the Denver Energy Center office leasing page. https://www.denverenergycenter.com/office-leasing',
    'owner_controls': f'Illustrative AI edit of a Denver Energy Center interior. Frederic Remington, The Broncho Buster, Denver Art Museum 2013.91, open access. {CREDIT} Placement requires a site review. No loan or sale of the museum work is proposed. {HOME} {ART}2013.91',
    'owner_city': 'The permit route depends on use and footprint. Confirm temporary use with Community Planning and Development and review fire requirements with Denver Fire. Private-property events can have additional permits. '
                  + CITY + 'Fire-Department/Permits-Licensing/Fire-Safety-Operational-Permit-Groups/Assembly-Occupancies-and-Special-Events '
                  + 'https://www.denvergov.org/files/assets/public/v/4/community-planning-and-development/documents/ds/building-codes/policies/admin_142a.pdf',
    'owner_ask': 'No event date, license or funded feasibility scope has been agreed. The property and construction teams can rule out a room or window at the site visit. Property photograph from https://www.denverenergycenter.com/urban-plaza',
}


def box(slide, x, y, w, h, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.line.fill.background()
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(color)
    return shape


def label(slide, value, x, y, w, h, size, color=INK, family=SANS, bold=False, align=None):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.word_wrap = True
    frame.margin_top = frame.margin_right = frame.margin_bottom = frame.margin_left = 0
    for i, line in enumerate(value.split('\n')):
        p = frame.add_paragraph() if i else frame.paragraphs[0]
        p.text = line
        p.alignment = align or PP_ALIGN.LEFT
        p.space_before = p.space_after = Pt(0)
        p.line_spacing = 1.02
        p.font.name = family
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = RGBColor.from_string(color)
    return shape


def media_inputs():
    # The presentation embeds its source photographs, so a clone can rebuild
    # even when the local research archive is unavailable.
    existing = EDITIONS / 'six-slide-brief' / (ID + '.pptx')
    images = {}
    if existing.exists():
        for slide in Presentation(existing).slides:
            for shape in slide.shapes:
                if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                    images[shape.name] = shape.image.blob
    for name in ('painting', 'towers', 'sculpture', 'arrival'):
        source = MEDIA / (name + '.jpg')
        if source.exists():
            images[name] = source.read_bytes()
        if name not in images:
            raise FileNotFoundError(f'Missing owner deck image {name}: {source}')
    return images


def photo(slide, images, name, x, y, w, h, focus=.5):
    shape = slide.shapes.add_picture(BytesIO(images[name]), Inches(x), Inches(y), Inches(w), Inches(h))
    shape.name = name
    iw, ih = shape.image.size
    if iw / ih > w / h:
        clip = 1 - w * ih / (h * iw)
        shape.crop_left, shape.crop_right = clip * focus, clip * (1 - focus)
    else:
        clip = 1 - h * iw / (w * ih)
        shape.crop_top, shape.crop_bottom = clip * focus, clip * (1 - focus)


def imprint(slide, section, page, total, dark=False):
    c = MINT if dark else MUTED
    label(slide, section.upper(), .56, .38, 8, .28, 10, c, bold=True)
    label(slide, f'{page:02d} / {total:02d}', WIDTH-1.5, 7.05, .95, .23, 10, c, align=PP_ALIGN.RIGHT)


def block(slide, item, x, y, w, dark=False):
    head, body = item
    label(slide, head, x, y, w, .34, 16, MINT if dark else GREEN, bold=True)
    label(slide, body, x, y+.41, w, 1.22, 17, PAPER if dark else INK)


def signature(slide, x, y, side):
    slide.shapes.add_picture(str(BASE/'assets/common-altitude-owner-mark.png'), Inches(x), Inches(y), Inches(side), Inches(side))


def caption(slide, text, x, y, w, credit=False):
    label(slide, text + ('\n' + CREDIT if credit else ''), x, y, w, .45, 10, MUTED)


def spread(slide, data, page, total):
    """Two reading patterns for the longer evidence and planning pages."""
    imprint(slide, data['section'], page, total)
    label(slide, data['title'], .55, .86, 12.23, .83, 41, family=SERIF)
    label(slide, data['subtitle'], .59, 1.85, 12.06, .88, 20)
    facts = data['facts']
    metrics = facts[0][0][0].isdigit() or facts[0][0].startswith('$')
    if metrics:
        box(slide, .58, 2.94, 12.15, 1.62, GREEN)
        label(slide, data['aside'].upper(), .84, 3.08, 11.55, .25, 10, MINT, bold=True)
        width = 11.64 / len(facts)
        for index, (value, detail) in enumerate(facts):
            x = .84 + width * index
            label(slide, value, x, 3.37, width - .18, .57, 31, PAPER, SERIF)
            label(slide, detail, x, 4.00, width - .16, .48, 12.5, PAPER)
        for index, (head, body) in enumerate(data['items']):
            x = .59 + index * 6.20
            label(slide, head, x, 4.88, 5.85, .36, 17, GREEN, bold=True)
            label(slide, body, x, 5.33, 5.84, 1.28, 16)
    else:
        box(slide, 8.40, 2.86, 4.35, 3.75, 'E5EBE2')
        label(slide, data['aside'].upper(), 8.65, 3.07, 3.81, .30, 11, MUTED, bold=True)
        for index, (head, body) in enumerate(facts):
            y = 3.57 + index * .91
            label(slide, head, 8.65, y, 3.84, .33, 16, GREEN, bold=True)
            label(slide, body, 8.65, y + .33, 3.82, .54, 14)
        for index, (head, body) in enumerate(data['items']):
            y = 2.91 + index * 1.77
            box(slide, .59, y, 7.47, .01, RULE)
            label(slide, head, .59, y + .18, 7.45, .38, 18, GREEN, bold=True)
            label(slide, body, .59, y + .64, 7.45, 1.16, 17)
    label(slide, data['note'], .59, 6.79, 11.52, .56, 12, MUTED)
    if 'sources' in data:
        # Link the three publisher labels directly within the exported deck.
        for name, index in [('Property', 0), ('Denver', 3), ('Museum', 4)]:
            shape = next(sh for sh in slide.shapes if sh.has_text_frame and sh.text == name)
            shape.text_frame.paragraphs[0].runs[0].hyperlink.address = data['sources'][index][1]


def draw(slide, data, images, page, total):
    layout = data['layout']
    title, sub, items = data['title'], data['subtitle'], data['items']
    box(slide, 0, 0, WIDTH, HEIGHT, GREEN if layout == 'owner_city' else PAPER)
    if layout == 'owner_cover':
        imprint(slide, data['eyebrow'], page, total)
        signature(slide, .57, 1.14, .74)
        label(slide, title.replace(' ', '\n'), .53, 2.03, 4.65, 1.98, 62, family=SERIF)
        label(slide, sub, .58, 4.38, 4.06, 1, 24, GREEN, bold=True)
        label(slide, items[0], .58, 5.57, 4.1, 1.38, 17)
        photo(slide, images, 'painting', 5.04, 0, WIDTH-5.04, 6.88, .24)
        caption(slide, data['caption'], 5.16, 6.98, 6.6, True)
    elif layout == 'owner_terms':
        imprint(slide, 'Venue terms', page, total)
        label(slide, title, .55, .98, 12.2, .92, 45, family=SERIF)
        label(slide, sub, .58, 2.02, 9.8, .95, 24)
        box(slide, .57, 3.22, 7.38, .014, RULE)
        block(slide, items[0], .58, 3.48, 6.99)
        block(slide, items[1], .58, 5.05, 7)
        box(slide, 8.22, 3.22, 4.52, 3.47, GREEN)
        label(slide, data['example'][0], 8.59, 3.57, 3.83, 1, 50, PAPER, SERIF)
        label(slide, data['example'][1], 8.61, 4.57, 3.74, .84, 19, PAPER)
        label(slide, data['note'], 8.61, 5.64, 3.73, .86, 13, MINT)
    elif layout == 'owner_exposure':
        imprint(slide, 'Project exposure', page, total)
        label(slide, title, .53, .99, 6.25, 1.8, 43, family=SERIF)
        label(slide, sub, .57, 2.98, 5.83, 1.2, 23)
        photo(slide, images, 'towers', 7.04, 0, WIDTH-7.04, 4.19)
        caption(slide, data['caption'], 7.06, 4.25, 5.8)
        for j, item in enumerate(items):
            x = .58 + j * 4.23
            box(slide, x, 4.83, 3.82, .014, RULE)
            block(slide, item, x, 5.03, 3.82)
    elif layout == 'owner_controls':
        imprint(slide, 'Property operations', page, total)
        label(slide, title, .54, .91, 12.2, .94, 44, family=SERIF)
        photo(slide, images, 'sculpture', .57, 2.12, 6.16, 4.19)
        caption(slide, data['caption'], .58, 6.46, 6.18, True)
        label(slide, sub, 7.08, 2.07, 5.69, 1.15, 19)
        for j, (head, body) in enumerate(items):
            y = 3.49 + j * 1.12
            label(slide, head, 7.08, y, 5.62, .32, 15, GREEN, bold=True)
            label(slide, body, 7.08, y+.32, 5.66, .8, 15)
    elif layout == 'owner_city':
        imprint(slide, 'City coordination', page, total, True)
        label(slide, title, .53, 1.01, 11.95, 1.1, 51, PAPER, SERIF)
        label(slide, sub, .58, 2.46, 9.9, 1.13, 25, PAPER)
        for j, item in enumerate(items):
            x = .58 + j * 4.23
            box(slide, x, 4.34, 3.82, .014, MINT)
            block(slide, item, x, 4.63, 3.85, True)
    elif layout == 'spread':
        spread(slide, data, page, total)
    elif layout == 'owner_ask':
        imprint(slide, 'Next step', page, total)
        label(slide, title, .54, .98, 6.75, 1.72, 43, family=SERIF)
        label(slide, sub, .57, 2.78, 6.49, 1.05, 23)
        for j, item in enumerate(items):
            block(slide, item, .58, 4.04+j*1.1, 6.4)
        label(slide, data['note'], .58, 6.73, 6.48, .5, 14, MUTED)
        photo(slide, images, 'arrival', 7.53, 0, WIDTH-7.53, 6.88)
        caption(slide, data['caption'], 7.55, 7.01, 4.45)
    else:
        raise ValueError(f'Unknown owner layout {layout}')


def build(edition):
    dest_dir = EDITIONS / edition
    deck = json.loads((dest_dir / "slides.json").read_text())
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(WIDTH), Inches(HEIGHT)
    prs.core_properties.title = deck['title']
    prs.core_properties.author = prs.core_properties.last_modified_by = 'Common Altitude'
    prs.core_properties.subject = 'Denver Energy Center owner proposal'
    prs.core_properties.comments = ''
    images = media_inputs()
    script = ['# Common Altitude at Denver Energy Center', '', 'Owner proposal · November 19, 2026', '']
    for page, data in enumerate(deck['slides'], 1):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        draw(slide, data, images, page, len(deck['slides']))
        slide.notes_slide.notes_text_frame.text = NOTES.get(data['layout'], data.get('note', ''))
        if 'sources' in data:
            slide.notes_slide.notes_text_frame.text += '\n' + '\n'.join(url for _, url in data['sources'])
        script.extend([f"## {page}. {data['title']}", ''])
        if 'eyebrow' in data:
            script.extend([data['eyebrow'], ''])
        script.extend([data['subtitle'], ''])
        for item in data['items']:
            script.extend([f'**{item[0]}**\n\n{item[1]}' if isinstance(item, list) else item, ''])
        if 'facts' in data:
            script.extend(['**' + data['aside'] + '**', ''])
            script.extend(f'- {a} · {b}' for a, b in data['facts'])
            script.append('')
        if 'sources' in data:
            script.extend([' · '.join(f'[{name}]({url})' for name,url in data['sources']), ''])
        if 'example' in data:
            script.extend([' '.join(data['example']), ''])
        if 'note' in data:
            script.extend([data['note'], ''])
        if 'caption' in data:
            credit = ' ' + CREDIT if data['layout'] in ('owner_cover','owner_controls') else ''
            script.extend([f"*{data['caption']}.{credit}*", ''])
    dest = dest_dir / (ID+'.pptx')
    temp = dest.with_suffix('.building')
    prs.save(temp)
    temp.replace(dest)
    (dest_dir / (ID+'.md')).write_text('\n'.join(script).rstrip()+'\n')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edition', choices=('full-proposal', 'six-slide-brief'), default='full-proposal', nargs='?')
    build(parser.parse_args().edition)
