from pathlib import Path
p=Path(__file__).parent
template=(p/'index.template.html').read_text()
data=(p/'historical.json').read_text().replace('<','\\u003c')
engine=(p/'engine.js').read_text()
(p/'E7Q_Offline_Intake_Studio.html').write_text(template.replace('__DATA__',data).replace('__ENGINE__',engine))
