"""Verify final AI evidence, mirrored submission files and Office ZIP integrity.

Uses standard library; additionally verifies PDF text/page count with PyMuPDF
when installed. This does not replace visual review of slide/page layout.
"""
from pathlib import Path
import csv
import hashlib
import json
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    canonical = ROOT / '03_models_benchmark/comparison/issue25_clean_weather'
    audit = ROOT / '03_models_benchmark/comparison/final_review_20261217'
    rain = json.loads((audit/'rain_rerun_20261217.json').read_text(encoding='utf-8'))
    weather = json.loads((canonical/'yolo_weather_metrics.json').read_text(encoding='utf-8'))
    check(rain == weather['rain'], 'Canonical rain differs from verified RGB rerun')
    check(abs(rain['full']['map50'] - .47280912318801144) < 1e-12, 'Unexpected rain mAP50')
    check(rain['full']['confidence'] == rain['clean']['confidence'] == .531, 'Confidence changed')
    check(rain['full']['num_images'] == 327 and rain['clean']['num_images'] == 149, 'Rain count differs')
    check(rain['augmentation']['color_space_protocol'] == 'BGR->RGB for Albumentations, RGB->BGR for YOLO predict', 'RGB provenance missing')
    with (canonical/'summary.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    for subset,key in [('full','full'),('full_same_classes','full_same_supported_classes'),('clean','clean')]:
        row = next(r for r in rows if r['model']=='yolo_rain' and r['subset']==subset)
        check(abs(float(row['value'])-rain[key]['map50'])<1e-12, 'Summary CSV mismatch')
    roi = json.loads((canonical/'roi_clean_metrics.json').read_text(encoding='utf-8'))
    yolo = json.loads((canonical/'yolo_clean_metrics.json').read_text(encoding='utf-8'))
    check(roi['test']['fp32']['clean']['samples']==235, 'Clean ROI count differs')
    check(yolo['test']['clean']['supported_class_ids']==[0,2,3,4,7,8], 'Clean detector classes differ')
    with (ROOT/'05_firmware_esp32s3/mock_inference_test/results/bench_roi11_run1.csv').open(encoding='utf-8-sig') as f:
        board = list(csv.reader(f))
    b = next(r for r in board if len(r)>4 and r[1]=='pipeline' and r[3]=='B_qvga_roi160')
    check(float(b[9])==301.72 and float(b[10])==3.3, 'Board source does not match dated benchmark')
    with (ROOT/'05_firmware_esp32s3/mock_inference_test/results/bench_roi11_soak30m.csv').open(encoding='utf-8-sig') as f:
        soak = [r for r in csv.reader(f) if len(r)>9 and r[1]=='soak']
    check(len(soak)==178 and soak[-1][4]=='1800' and all(r[-1]=='0' for r in soak), 'Soak evidence mismatch')

    submission=next(p for p in ROOT.iterdir() if p.is_dir() and p.name.startswith('Nộp'))
    checked_office=0
    for source in (ROOT/'06_reports_slides').iterdir():
        if source.suffix not in ('.pptx','.docx') or '007' not in source.name:
            continue
        with zipfile.ZipFile(source) as z:
            check(z.testzip() is None, f'Corrupt Office ZIP: {source}')
            for name in z.namelist():
                if name.endswith('.xml'):
                    ET.fromstring(z.read(name))
        for target in submission.rglob(source.name):
            if 'AI_TinyML' not in target.parts:
                check(sha(source)==sha(target), f'Submission Office mirror differs: {target}')
        checked_office+=1
    sums=submission/'SHA256SUMS.txt'
    check(sums.is_file(), 'Submission checksum manifest missing')
    count=0; listed=set()
    for line in sums.read_text(encoding='utf-8').splitlines():
        digest,rel=line.split('  ',1)
        check('..' not in Path(rel).parts, 'Unsafe checksum path')
        check(sha(submission/rel)==digest, f'Submission checksum differs: {rel}')
        listed.add(rel);count+=1
    expected={p.relative_to(submission).as_posix() for p in submission.rglob('*') if p.is_file() and p!=sums}
    check(listed==expected, 'Checksum manifest does not cover every submission file')

    pdf_status='not_checked (install pymupdf for PDF text/page verification)'
    try:
        import pymupdf
    except ImportError:
        pass
    else:
        checked=0
        for file in submission.rglob('*.pdf'):
            if len(file.relative_to(submission).parts)>4:
                continue
            with pymupdf.open(file) as doc:
                if file.name.startswith('Báo cáo'):
                    check(len(doc)==29, 'Report pagination changed')
                    text=doc[22].get_text()
                    check('47,28' in text and '45,68' not in text and '17/12' in text, 'Report PDF rain text stale')
                else:
                    check(len(doc)==16, 'Slide page count differs')
                    text=doc[8].get_text().replace('\xa0',' ')
                    check('2.15 / Ultralytics 8.4.215 (CPU)' in text, 'Slide PDF CPU provenance stale')
                checked+=1
        pdf_status=f'{checked} PDFs verified'
    print(json.dumps(dict(status='passed',office_files=checked_office,submission_files=count,
                          rain_rgb=True,metrics_and_board_sources=True,pdf=pdf_status),indent=2))


if __name__=='__main__':
    main()
