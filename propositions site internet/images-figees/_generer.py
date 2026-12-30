# Pages de test avec image figée : copies des pages domaines en ligne, seule la vidéo de fond est remplacée.
import re, os
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
T=[('contentieux-civil','civil-livre','test-civil'),('contentieux-commercial','commercial-echecs','test-commercial'),
   ('conseil-juridique','conseil-signature','test-conseil-1'),('conseil-juridique','conseil-signature-rapprochee','test-conseil-2')]
for page,img,nom in T:
    h=open(ICI+'../../domaines/'+page+'.html',encoding='utf-8').read()
    h,n=re.subn(r'(<div class="filigrane-img" style="background-image:url\()[^)]*(\)">)\s*<video.*?</video>',r'\g<1>'+img+r'.jpg\2',h,flags=re.S); assert n==1
    h=re.sub(r'((?:href|src)=")(?!https?:|#|mailto:|\.\./)([\w-]+\.html)',r'\1../../domaines/\2',h)
    h=re.sub(r'((?:href|src|poster)="|url\()\.\./(?!\.\./)',r'\1../../',h)
    h=h.replace('<title>','<meta name="robots" content="noindex">\n<title>Test image figée : ',1)
    open(ICI+nom+'.html','w',encoding='utf-8').write(h)
