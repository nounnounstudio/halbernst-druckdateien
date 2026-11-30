import csv,json,re,io
P=json.load(open('kunst-pd/plan.json'))
B='https://raw.githubusercontent.com/nounnounstudio/halbernst-druckdateien/main/kunst-kat/'
def tmpl(f):
    r=list(csv.reader(open(f)));t=r[1][0];return [x for x in r[1:] if x[0]==t]
T={'Hoodie':tmpl('neu2/neu_hoodies.csv'),'Tasse':tmpl('neu2/neu_tassen.csv'),'Stofftasche':tmpl('neu2/neu_taschen.csv'),'Trinkflasche':tmpl('neu2/neu_flaschen.csv')}
NAME={'Hoodie':'Hoodie','Tasse':'Tasse','Stofftasche':'Stofftasche','Trinkflasche':'Trinkflasche'}
PROD={
'Hoodie':'<h3>Das Design</h3><ul><li>Großes Motiv auf der Brust</li><li>Auf hellen Hoodies dunkle Schrift, auf dunklen Hoodies helle Schrift</li></ul><h3>Der Hoodie</h3><ul><li>Klassischer Unisex-Kapuzenpullover (Gildan 18500)</li><li>50 % Baumwolle, 50 % Polyester, weich und pflegeleicht</li><li>Doppelt gefütterte Kapuze, Kängurutasche, Rippbündchen</li><li>Neun Farben, Größen S bis 3XL</li></ul><h3>Pflege</h3><ul><li>Auf links und mit ähnlichen Farben waschen</li><li>Nicht über dem Druck bügeln</li></ul>',
'Tasse':'<h3>Das Design</h3><ul><li>Motiv auf beiden Seiten der Tasse, für Links- und Rechtshänder gut zu sehen</li></ul><h3>Die Tasse</h3><ul><li>Weiße Keramiktasse, 11 oz (ca. 330 ml)</li><li>Glänzende Oberfläche, farbintensiver Druck</li></ul>',
'Stofftasche':'<h3>Das Design</h3><ul><li>Großes Motiv auf der Vorderseite</li></ul><h3>Die Tasche</h3><ul><li>100 % Baumwolle, in Weiß oder Natur</li><li>Lange Henkel mit verstärkten Nähten</li><li>Fassungsvermögen ca. 10 Liter</li></ul>',
'Trinkflasche':'<h3>Das Design</h3><ul><li>Motiv groß auf der Vorderseite der Flasche</li></ul><h3>Die Flasche</h3><ul><li>Weiße Edelstahl-Isolierflasche, 17 oz (ca. 500 ml)</li><li>Doppelwandig vakuumisoliert: hält Getränke ca. 6 Stunden warm oder kalt</li><li>Auslaufsicherer Deckel, ca. 25,5 cm hoch, 7 cm Durchmesser</li><li>Bitte von Hand spülen, nicht für die Spülmaschine geeignet</li></ul>'}
END='<h3>Herstellung und Lieferung</h3><p>Jedes Stück wird erst nach deiner Bestellung für dich bedruckt. Das vermeidet Überproduktion. Die Lieferung innerhalb Deutschlands dauert in der Regel 4 bis 7 Werktage.</p>'
for k,fn in [('Hoodie','kunst_hoodies'),('Tasse','kunst_tassen'),('Stofftasche','kunst_taschen'),('Trinkflasche','kunst_flaschen')]:
    o=io.StringIO();w=csv.writer(o,quoting=csv.QUOTE_ALL);w.writerow(["Product Title","Product Description","Product UID","Print File URL","Should Publish Images?"])
    for x in [p for p in P if p['kategorie']==k]:
        sp=re.sub(r'[.!]+$','',(x['oben']+' '+x['unten']).strip())
        title=f"{sp} | {NAME[k]} mit Kunstmotiv"
        desc=f"<p><strong>{x['oben']} {x['unten']}</strong></p><p>Ein alter Klassiker mit neuem Text. Das Bild stammt von {x['quelle']} und ist gemeinfrei, der Spruch ist von Halbernst.</p>"+PROD[k]+END
        assert '–' not in desc
        for r in T[k]:
            s=x['slug']
            if k=='Hoodie': url=B+f"hoodie/{s}_{'dunkel' if '_dunkel_' in r[3] else 'hell'}_hoodie.png"
            elif k=='Tasse': url=B+f'tasse/{s}_tasse.png'
            elif k=='Stofftasche': url=B+f'tasche/{s}_tasche.png'
            else: url=B+f'flasche/{s}_flasche.png'
            w.writerow([title,desc,r[2],url,'yes'])
    open(f'kunst-kat/{fn}.csv','w').write(o.getvalue())
    print(fn,o.getvalue().count('\n')-1)
